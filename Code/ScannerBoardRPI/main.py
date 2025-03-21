import sys
import os
from sense_hat import SenseHat
from time import sleep, time
from datetime import datetime
from gpiozero import LED, Button
from picamera2 import Picamera2
from braille_to_txt import convert_to_braille
from send import send

# Initialize button
button = Button(25)

# Initialize camera
cam = Picamera2()

# Initialize sensehat
sensehat = SenseHat()
sensehat.clear()

def get_button():
    return button

def get_sensehat():
    return sensehat

def get_camera():
    return cam

def capture_image():
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    image_out_location = f"images/image_{timestamp}.jpg"
   
    if not os.path.exists("images"):
        os.makedirs("images")
        print("Images directory created.")

    # Turn on LEDs for better lighting
    sensehat.clear((255, 255, 255))
    
    # Configure the camera
    cam_config = cam.create_still_configuration(main={"size": (3280, 2464)})  # Max resolution
    cam.configure(cam_config)
    cam.start()
   
    # Apply digital zoom-out by setting ROI (region of interest)
    cam.set_controls({"ScalerCrop": (200, 400, 2800, 2100)})  # Adjusted for a wider view to capture entire document

    cam.capture_file(image_out_location)
    sleep(1)
    print("Image file saved:", image_out_location)
   
    cam.stop()
    sensehat.clear()
    return image_out_location


def extract_text(file_path):
    # ml algo
    return
   
def run():
    print("Wait for user to press button to capture image...")
    last_press_time = 0  # Timestamp to handle debounce
    debounce_time = 0.5  # 500ms debounce threshold
   
    while True:
        try:
            if button.is_pressed:
                current_time = time()
                if current_time - last_press_time > debounce_time:  # Debounce check
                    last_press_time = current_time
                    file_path = capture_image()
                    # txt_file_path = extract_text(file_path)
                    # with open(txt_file_path, "r") as file:
                    #    content = file.read()
                    # braille_output = convert_to_braille(content)
                    # print("Braille Translation:")
                    # for word in braille_output:
                    #    print(word)
                    # send(braille_output)
        except IOError as e:
            print(f"Error: Button failure detected - {e}")

if __name__ == "__main__":
    run()