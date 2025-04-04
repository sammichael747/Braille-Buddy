import RPi.GPIO as GPIO
from gpiozero import DistanceSensor
import time
import socket
import json
import pickle
import threading
import time

"""
Pin Map
[PIN1, PIN4]
[PIN2, PIN5]
[PIN3, PIN6]
"""

IN_RANGE = 7

received = threading.Event()

mutex = threading.Lock()

decoded_data = None

test_questions = None

override = False

complete = True

index = 0

# Define GPIO pins for each dot
PIN1 = 19    
PIN2 = 12
PIN3 = 23
PIN4 = 6
PIN5 = 27
PIN6 = 17

# Set up GPIO 
GPIO.setmode(GPIO.BCM)
GPIO.setup([PIN1, PIN2, PIN3, PIN4, PIN5, PIN6], GPIO.OUT, initial=GPIO.LOW)

distance_sensor = DistanceSensor(echo=5, trigger=25)

def output_pins(pin1_on, pin2_on, pin3_on, pin4_on, pin5_on, pin6_on):
    """
    Output the pins
    """
    GPIO.output(PIN1, not pin1_on)
    GPIO.output(PIN2, not pin2_on)
    GPIO.output(PIN3, not pin3_on)
    GPIO.output(PIN4, not pin4_on)
    GPIO.output(PIN5, not pin5_on)
    GPIO.output(PIN6, not pin6_on)
    
def clear_pins():
    """
    Clears the GPIO pins
    """
    GPIO.output([PIN1, PIN2, PIN3, PIN4, PIN5, PIN6], GPIO.LOW)
    
def receive():
    """
    Loop forever waiting until data received from socket
    """
    global decoded_data
    global override
    global complete
    bb_rpi_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM) 
    bb_rpi_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1) 
    bb_rpi_socket.bind(('0.0.0.0', 6000)) 
    bb_rpi_socket.listen(1) 

    print("Braille Board ready, waiting for connections...") 

    while True:
        connection_socket, connection_address = bb_rpi_socket.accept() 

        print(f"Connection from {connection_address}") 

        try:
            data = b'' 
            while True:
                piece = connection_socket.recv(8192)
                if not piece:
                    break
                data += piece  
            decoded_data = pickle.loads(data)
            if decoded_data != "complete" and decoded_data != "next" and not complete:
                with mutex:
                    override = True
            received.set()
        except Exception as e:
            print(f"Error with receive: {str(e)}")
        
    connection_socket.close()
    
def process():
    global decoded_data
    global learning_question
    global index
    global test_questions
    global override
    global complete
    while True:
        received.wait()
        
        if isinstance(decoded_data, str):
            print("Learning Mode Message") 
            if decoded_data == "next":
                print(test_questions[0][index][0][0], test_questions[0][index][1][0], test_questions[0][index][2][0], test_questions[0][index][0][1], test_questions[0][index][1][1], test_questions[0][index][2][1])
                output_pins(test_questions[0][index][0][0], test_questions[0][index][1][0], test_questions[0][index][2][0], test_questions[0][index][0][1], test_questions[0][index][1][1], test_questions[0][index][2][1])
                index += 1
            if decoded_data == "complete":
                index = 0
                test_questions = None
                clear_pins()
        elif isinstance(decoded_data, list) and len(decoded_data) >= 1:
            if decoded_data[0] == [[True, True], [True, True], [True, True]]:
                decoded_data.pop(0)
                print("Start Learning Mode") 
                #print(f"Data received: {decoded_data}\n") # For debugging will remove late
                print(decoded_data[0][index][0][0], decoded_data[0][index][1][0], decoded_data[0][index][2][0], decoded_data[0][index][0][1], decoded_data[0][index][1][1], decoded_data[0][index][2][1])
                output_pins(decoded_data[0][index][0][0], decoded_data[0][index][1][0], decoded_data[0][index][2][0], decoded_data[0][index][0][1], decoded_data[0][index][1][1], decoded_data[0][index][2][1])
                test_questions = decoded_data
                index += 1
            else:
                print("Start Reading Mode") 
                while True:
                    complete = False
                    for word in decoded_data: 
                        if override:
                            break
                        while not distance_sensor.in_range:
                            time.sleep(0.5)
                        if isinstance(word[0][0], bool):
                            #print(word)
                            print(word[0][0], word[1][0], word[2][0], word[0][1], word[1][1], word[2][1])
                            output_pins(word[0][0], word[1][0], word[2][0], word[0][1], word[1][1], word[2][1])
                            time.sleep(1)
                            clear_pins()
                        else:
                            print(word)
                            for half in word:
                                #print(half)
                                print(half[0][0], half[1][0], half[2][0], half[0][1], half[2][0], half[2][1])
                                output_pins(half[0][0], half[1][0], half[2][0], half[0][1], half[2][0], half[2][1])
                                time.sleep(1)
                                clear_pins()
                    if override:
                        with mutex:
                            override = False
                    else:
                        complete = True
                        break
        
        received.clear()

if __name__ == "__main__":
    receive_thread = threading.Thread(target=receive)
    mapping_thread = threading.Thread(target=process)
    receive_thread.start()
    mapping_thread.start()
    receive_thread.join()
    mapping_thread.join()
    
