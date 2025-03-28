import sys
import os
from sense_hat import SenseHat
from time import sleep, time
from datetime import datetime
from gpiozero import LED, Button
from picamera2 import Picamera2
from braille_to_txt import convert_to_braille
from send import send
import cv2
import pytesseract
from PIL import Image
import numpy as np
import subprocess
import socket
import pickle

BB_RPI_IP = "localhost" # Change to "localhost" for testing on local machine
BB_RPI_PORT = 6000

# Initialize button
button = Button(25)
# Initialize sensehat
sensehat = SenseHat()
sensehat.clear()
# Initialize camera
# cam = Picamera2()

def send(message):
    """
    Send a message to the braille board rpi
    """
    sb_rpi_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        sb_rpi_socket.connect((BB_RPI_IP, BB_RPI_PORT))
        data = pickle.dumps(message)
        sb_rpi_socket.send(data)
    except Exception as e:
        return f"Error with send: {str(e)}" 

    sb_rpi_socket.close()

def process_image(image_path):
    # Process the image for better OCR results
    # Load the image
    img = cv2.imread(image_path)
    
    # Convert to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
    # Apply threshold to get clearer text
    _, thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY | cv2.THRESH_OTSU)
    
    return img, thresh

def extract_text(image):
    # Extract text from the processed image using pytesseract
    text = pytesseract.image_to_string(image)
    return text

def capture_image(output_file="capture.jpg"):
    """Capture an image using libcamera-still command line tool"""
    # Use libcamera-still to capture an image
    subprocess.run([
        "libcamera-still", 
        "-o", output_file,
        "--width", "1640",
        "--height", "1232",
        "--nopreview"
    ])
    
    return output_file
   
def run():
    
    print("Wait for user to press button to capture image...")
    last_press_time = 0  # Timestamp to handle debounce
    debounce_time = 0.5  # 500ms debounce threshold
    
    if not os.path.exists("images"):
         os.makedirs("images")
         print("Images directory created.")

    if not os.path.exists("processed_images"):
         os.makedirs("images")
         print("Images directory created.")

    while True:
        try:
            if button.is_pressed:
                print("Button Press Detected")
                current_time = time()
                if current_time - last_press_time > debounce_time:  # Debounce check
                    last_press_time = current_time
                    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
                    image_out_location = f"images/image_{timestamp}.jpg"
                    sensehat.clear((255,255,255))
                    file_path = capture_image(image_out_location)
                    sensehat.clear((0,0,0))
                    # Process the image
                    original, processed = process_image(file_path)
                    print("file path : ", file_path)
                    print("processed : ", processed)

                    # Save processed image for debugging
                    processed_path = "processed_" + file_path
                    cv2.imwrite(processed_path, processed)
                    print(f"Processed image saved as: {processed_path}")
                    
                    # Extract text
                    text = extract_text(processed)
                    
                    # Print the extracted text
                    print("\n--- Extracted Text ---")
                    print(text)
                    print("---------------------\n")
            
                    braille_output = convert_to_braille(text)
                    print("Braille Translation:")
                    for word in braille_output:
                       print(word)
                    # send(braille_output)
        except IOError as e:
            print(f"Error: Button failure detected - {e}")

if __name__ == "__main__":
    run()
