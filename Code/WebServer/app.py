from flask import Flask, render_template, request, session, Response
import socket
import random
import string
import os
import pickle
import requests as db_rq
import time

from braille_to_txt import convert_to_braille, convert_to_grd1_braille

app = Flask(__name__)

app.secret_key = os.urandom(8)

BB_RPI_IP = "sammpi.local" 
BB_RPI_PORT = 6000 

DB_RPI_IP = "raspberrypi.local" 

def send_to_bb_rpi(message):
    """
    Send message to braille board rpi
    """
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM) 
    
    try:
        server_socket.connect((BB_RPI_IP, BB_RPI_PORT))
        data = pickle.dumps(message)
        server_socket.send(data)
    except Exception as e:
        return Response(f'Error with send: {str(e)}', status=400)
        
    server_socket.close()

def braille_test_data():
    """
    Get 10 random characters that can be used for the test and configure the data for the test
    """
    session["chars"] = random.choices(string.ascii_letters.upper() + '.,# ', k=10) 
    session["index"] = 0 
    session["score"] = 0 
    return boolean_matrix_conversion(session["chars"], 0)

def boolean_matrix_conversion(chars, mode):
    """
    Algorithm to convert the character list to braille (3 by 2 boolean matrix) 
    The first append "[True, True], [True,True], [True, True]" indicates that we are in learning mode
    Mode "0" indicates learning mode and mode "1" indicates reading mode
    """
    message = []
    if not mode:
        message.extend([[[True, True], [True, True], [True, True]]])
        message.append(convert_to_grd1_braille(chars))
        return message
    else:
        return convert_to_braille(chars)

@app.route('/upload', methods=['POST'])
def file_upload():
    """
    Upload the file to the server, convert data into braille and send to braille board rpi
    """
    file = request.files.get('file', '')

    if file is None or not file.filename.endswith(".txt"):
        return Response('File upload error', status=400)

    try:
        file_char_str = file.read().decode('utf-8')
    except Exception as e:
        return Response(f'File decode error: {str(e)}', status=400)

    file_char_converted = boolean_matrix_conversion(file_char_str, 1)
    send_to_bb_rpi(file_char_converted)
    return render_template('reading_mode.html', uploaded = True) 

@app.route('/learning', methods=['POST'])
def start_braille_test():
    """
    Starts a braille test for the user
    """
    message = braille_test_data()
    send_to_bb_rpi(message)
    session["start_time"] = time.time()
    return render_template("braille_test.html")

@app.route('/submit', methods=['POST'])
def check_answer():
    """
    Check if the user's answer is correct and prepare for next question or end if test is over
    """
    char = request.form.get('char', '').upper()

    if char == session["chars"][session["index"]]:
        session["score"] += 1

    if session["index"] == 9:
        total_time = round(time.time() - session["start_time"], 2)
        print(session["email"], session["score"], total_time)
        status = db_rq.post(f"http://{DB_RPI_IP}:10000/data/addEntry", json = {"email": session["email"], "score": session["score"], "duration": total_time})
        if status.status_code != 200:
            return Response('Error with Test Data', status=400)
        send_to_bb_rpi("complete")
        return render_template("braille_test.html", answers = session["chars"], score = session["score"], complete_test = True, total_time = total_time)

    send_to_bb_rpi("next")
    session["index"] += 1
    return render_template("braille_test.html")

@app.route('/credentials', methods=['POST'])
def check_credentials():
    """
    Check if the user's login was correct or creates account for user
    """
    session["email"] = request.form.get("email")
    session["password"] = request.form.get("password")
    
    if request.form.get("option") == "login":
        status = db_rq.post(f"http://{DB_RPI_IP}:10000/account/login", json = {"email": session["email"], "password": session["password"]})
        if status.status_code == 200:
            session["logged_in"] = True
            return home()
        return Response('Incorrect login', status=400)
    elif request.form.get("option") == "sign_up":
        status = db_rq.post(f"http://{DB_RPI_IP}:10000/account/signUp", json = {"email": session["email"], "password": session["password"]})
        if status.status_code == 200:
            session["logged_in"] = True
            return home()
        return Response('Incorrect credential format. Email: Incorrect standard email format. Emails can also not be repeated. Password: Must be between 8-25 characters with no spaces.', status=400)

    return Response('Error with login/signup', status=400)

@app.route('/password/modal', methods=['POST'])
def change_password_modal():
    """
    Make the change password modal appear
    """
    status = db_rq.get(f"http://{DB_RPI_IP}:10000/data/tests?email={session['email']}")  
    if status.status_code == 200:
        tests = status.json()["data"]

    return render_template('settings.html', email = session["email"], password = "*" * len(session["password"]), change_password = True, tests = tests) 

@app.route('/password/cancel', methods=['POST'])
def change_password_cancel():
    """
    Make the change password modal cancel
    """
    return settings()

@app.route('/password/change', methods=['POST'])
def change_password():
    """
    Change the password of user
    """
    old_password = request.form.get("old_password")
    new_password = request.form.get("new_password")

    if old_password == new_password:
        return Response('Passwords can\'t match', status=400)

    if old_password == session["password"]:
        status = db_rq.post(f"http://{DB_RPI_IP}:10000/account/changePassword", json = {"email": session["email"], "password": old_password, "newPassword": new_password})
        if status.status_code == 200:
            session["password"] = new_password
            return settings()
        elif status.status_code == 400:
            return Response('Password doesn\'t match proper format. Password: Must be between 8-25 characters with no spaces.', status=400)
    else:
        return Response('Incorrect password', status=400)

    return Response('Problem with password change', status=400)

@app.route('/push/cloud', methods=['POST'])
def push_to_cloud():
    """
    Push the test score data to the firebase real time database
    """
    status = db_rq.post(f"http://{DB_RPI_IP}:10000/data/upload?email={session['email']}")
    if status.status_code == 200:
        return settings()
    return Response('Problem with pushing to cloud', status=400)

@app.route("/")
def home():
    if "logged_in" not in session:
        session["logged_in"] = False
    return render_template("index.html", logged_in = session["logged_in"])

@app.route('/learning')
def learning_mode():
    if not session["logged_in"]:
        return home()
    return render_template('learning_mode.html') 

@app.route('/reading')
def reading_mode():
    if not session["logged_in"]:
        return home()
    return render_template('reading_mode.html') 

def calculate_average(tests):
    """
    Calculate the average score of completed tests
    """
    if tests:
        total_score = sum(test['score'] for test in tests)
        average_score = total_score / len(tests)
        return round(average_score, 2)
    return 0

@app.route('/settings')
def settings():
    if not session["logged_in"]:
        return home()

    status = db_rq.get(f"http://{DB_RPI_IP}:10000/data/tests?email={session['email']}")  
    if status.status_code == 200:
        tests = status.json()["data"]
        average_score = calculate_average(tests)

    return render_template('settings.html', email = session["email"], password = "*" * len(session["password"]), change_password = False, tests = tests, average_score = average_score) 

@app.route('/dictionary',  methods=['GET', 'POST'])
def dictionary():
    if not session["logged_in"]:
        return home()
    if request.method == "POST":
        query = request.form.get('search_query', '').strip()
        braille_data = convert_to_braille(query)
        return render_template('dictionary.html', braille_data=braille_data, query=query)
    
    return render_template('dictionary.html', braille_data=None)

@app.route('/brailleinfo')
def brailleinfo():
    if not session["logged_in"]:
        return home()
    return render_template('braille_info.html')
    
if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=True)
