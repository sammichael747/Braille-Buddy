from sense_hat import SenseHat
from time import sleep
from datetime import datetime 
from gpiozero import LED, Button
from picamera2 import Picamera2
from braille_to_txt import convert_to_braille
from send import send

button = Button(25)

# Initialize camera 
cam = Picamera2()

# Initialize sensehat 
sensehat = SenseHat()

WHITE = (255,255,255)
BLANK = (0,0,0)
sensehat.clear(BLANK)


def capture_image():
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    image_out_location = f"images/image_{timestamp}.jpg"
    
    # Turn on all LEDs to a white to ensure good quality picture 
    sensehat.clear(WHITE)
    
    # Capture the image
    cam.start()
    cam.capture_file(image_out_location)
    sleep(5)
    print("Image file saved: ", image_out_location)
    cam.stop()
    # Clear the LEDs
    sensehat.clear(BLANK)
    return image_out_location

def extract_text(file_path):
    # ml algo
    return
    
def main():
    print("Wait for user to press button to capture image...")
    while True:
        if button.is_pressed:
            file_path = capture_image()
            # txt_file_path = extract_text(file_path)
            # with open(txt_file_path, "r") as file:
            #    content = file.read()
            # braille_output = convert_to_braille(content)
            # print("Braille Translation:")
            # for word in braille_output:
            #    print(word)
            # send(braille_output)
            
if __name__ == "__main__":
    main()

