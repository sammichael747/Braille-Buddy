from flask import Flask, render_template, request, session, Response
import socket
import random
import string
import os
import pickle
from braille_dict import charToMatrix

app = Flask(__name__)

app.secret_key = os.urandom(8)

BB_RPI_IP = "127.0.0.1"  # Will adjust to hostname after with needed library installed
BB_RPI_PORT = 5555 # Will adjust to proper port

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
    Algorithm to convert the character list to braille (2 by 3 boolean matrix) 
    The first append "[True, True, True],[True, True, True]" indicates that we are in learning mode
    Mode "0" indicates learning mode and mode "1" indicates reading mode
    """
    message = []
    if not mode:
        message.append([[True, True, True],[True, True, True]])

    for char in chars:
        message.append([[True, False, True],[False, True, False]])
    return message

@app.route('/upload', methods=['POST'])
def file_upload():
    """
    Upload the file to the server, convert data into braille and send to braille board rpi
    """
    file = request.files.get('file', '')

    if file is None or not file.filename.endswith(".txt"):
        return Response('File upload error', status=400)

    try:
        file_char_list = list(file.read().decode('utf-8'))
    except Exception as e:
        return Response(f'File decode error: {str(e)}', status=400)

    file_char_converted = boolean_matrix_conversion(file_char_list, 1)
    send_to_bb_rpi(file_char_converted)
    return render_template('reading_mode.html', uploaded = True) 

@app.route('/learning', methods=['POST'])
def start_braille_test():
    """
    Starts a braille test for the user
    """
    message = braille_test_data()
    send_to_bb_rpi(message)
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
        send_to_bb_rpi("complete")
        return render_template("braille_test.html", answers = session["chars"], score = session["score"], complete_test = True)

    send_to_bb_rpi("next")
    session["index"] += 1
    return render_template("braille_test.html")

@app.route("/")
def home():
    return render_template("index.html")

@app.route('/learning')
def learning_mode():
    return render_template('learning_mode.html') 

@app.route('/reading')
def reading_mode():
    return render_template('reading_mode.html') 

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=True)
