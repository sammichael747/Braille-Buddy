import sys
import os
from sense_hat import SenseHat
from time import sleep, time
from datetime import datetime
from gpiozero import LED, Button
from picamera2 import Picamera2
from braille_to_txt import convert_to_braille
import cv2
import numpy as np
import subprocess
import socket
import pickle
from image_to_txt import extract_text

BB_RPI_IP = "sammpi.local" # Change to "localhost" for testing on local machine
BB_RPI_PORT = 6000

# Image Directories 
IMAGES_DIR = "images"
PROCESSED_IMAGES_DIR = "processed_images"

def send(message):
    # Send a message to the braille board rpi
    
    sb_rpi_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        sb_rpi_socket.connect((BB_RPI_IP, BB_RPI_PORT))
        data = pickle.dumps(message)
        sb_rpi_socket.send(data)
    except Exception as e:
        return f"Error with send: {str(e)}" 

    sb_rpi_socket.close()

def capture_image(output_file_name="capture.jpg"):
    # Capture an image using libcamera-still command line tool
    
    output_file_path = f"{IMAGES_DIR}/{output_file_name}"
    # Use libcamera-still to capture an image
    subprocess.run([
        "libcamera-still", 
        "-o", output_file_path,
        "--width", "1640",
        "--height", "1232",
        "--nopreview"
    ])
    
    return output_file_path, output_file_name


def run():
    # Main function to continously run on Scanner Board RPI
    
    # Initialize and map button
    button = Button(25)
    
    # Initialize sensehat
    sensehat = SenseHat()
    sensehat.clear()

    print("Wait for user to press button to capture image...")
    last_press_time = 0  # Timestamp to handle debounce
    debounce_time = 0.5  # 500ms debounce threshold
    
    # Create directories to store raw images and post-processed images
    if not os.path.exists("images"):
         os.makedirs("images")
         print("Images directory created.")

    if not os.path.exists("processed_images"):
         os.makedirs("processed_images")
         print("Processed Images directory created.")

    while True:
        try:
            if button.is_pressed:
                print("Button Press Detected\n")
                current_time = time()
                if current_time - last_press_time > debounce_time:  # Debounce check
                    last_press_time = current_time
                    
                    # Get timestamp for filename
                    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
                    image_out_location = f"image_{timestamp}.jpg"
                    
                    # Turn on LEDs to ensure proper lighting when capturing image
                    sensehat.clear((255,255,255))
                    
                    # Capture image of document
                    file_path, file_name = capture_image(image_out_location)
                    
                    # Turn off LEDs
                    sensehat.clear((0,0,0))
                                        
                    # Extract text
                    text = extract_text(file_path, file_name)
                    
                    # Print the extracted text
                    print("\n--------- Extracted Text ---------\n")
                    print(text)
                    print("\n------------------ \n")
            
                    # Convert extracted text to Braille
                    braille_output = convert_to_braille(text)
                    print("\n--------- Braille Translation ---------\n")
                    for word in braille_output:
                       print(word)
                    print("\n------------------\n")
                    
                    # Send to Braille Board RPI
                    send(braille_output)
        except IOError as e:
            print(f"Error: Button failure detected - {e}")

if __name__ == "__main__":
    run()

