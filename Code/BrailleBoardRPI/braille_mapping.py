import RPi.GPIO as GPIO
from gpiozero import DistanceSensor
import time
from receive import getData


# Define GPIO pins for each dot
PIN1 = 17 
PIN2 = 27
PIN3 = 22
PIN4 = 23
PIN5 = 24
PIN6 = 6

# Pin map
pin_map = [
    [PIN1, PIN4],
    [PIN2, PIN5],
    [PIN3, PIN6]
]

# Set up GPIO 
GPIO.setmode(GPIO.BCM)
GPIO.setup([PIN1, PIN2, PIN3, PIN4, PIN5, PIN6], GPIO.OUT, initial=GPIO.LOW)

ultrasonic = DistanceSensor(echo=5, trigger=25)

def turn_on(pin: int):
    """ TURNS off the GPIO pin"""
    GPIO.output(pin, True)


def turn_off(pin: int):
    """ Turns on the GPIO pin"""
    GPIO.output(pin, False)


def clear_pins():
    """ Clears the GPIO pins"""
    GPIO.output([PIN1, PIN2, PIN3, PIN4, PIN5, PIN6], GPIO.LOW)
    

def display_braille_matrix(matrix: list[list[bool]]):
    """ Turns on/off each pin based on the matrix passed in"""
    for row in range(3):
        for col in range(2):
            if matrix[row][col]:
                turn_on(pin_map[row][col])
            else:
                turn_off(pin_map[row][col])

    

# Display braille until hand is in range of ultrasonic sensor
# words = getData()
# while (ultrasonic.wait_for_in_range()):
#     for word in words:
#         for matrix in word: # words can have multiple braille character
#             clear_pins()
#             display_braille_matrix(matrix)
#             time.sleep(3) # 3s wait bw each word


turn_on(PIN1)
time.sleep(5)
turn_off(PIN1)
  
GPIO.cleanup()      

