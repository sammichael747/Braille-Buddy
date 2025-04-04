import sys
import os
from gpiozero import Button
from time import time

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../ScannerBoardRPI")))

from main import run, capture_image
import main

def test_button_trigger():
    # Test that pressing the button triggers the image capture function
    
    button = Button(25)  # Initialize same button instance from run

    button_is_pressed = False
    
    print("Waiting for button press...")
    
    # Simulate logic in run function
    while(True):
        if button.is_pressed:
            button_is_pressed = True
            break # Break while loop

    return button_is_pressed

def test_debounce_logic():
    # Test debounce check to prevent multiple triggers
    
    button = Button(25)  # Initialize same button instance from run

    side_effect = [0, 0.3, 0.6]  # Simulate quick consecutive presses
    
    num = 0 # Keep track of number of times capture image would have been called
    
    last_press_time = 0
    debounce_time = 0.5
    if button.is_pressed:
        current_time = time()
        if current_time - last_press_time > debounce_time:  # Debounce check
            last_press_time = current_time
            num+=1
   
    return num==1
   

if __name__ == "__main__":
    # Run test button trigger test first
    test_button_trigger_bool = test_button_trigger()
    if (test_button_trigger_bool):
        print("test_button_trigger Test PASSED.\n")
    else:
        print("test_button_trigger Test FAILED.\n")

    # Run test for debounce logic
    test_debounce_logic_bool = test_debounce_logic()
    if (test_debounce_logic_bool):
        print("test_debounce_logic Test PASSED.\n")
    else:
        print("test_debounce_logic Test FAILED.\n")
    