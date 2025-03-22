import cv2
import pytesseract
import time
from PIL import Image
import numpy as np
import subprocess
import os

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

def process_image(image_path):
    """Process the image for better OCR results"""
    # Load the image
    img = cv2.imread(image_path)
    
    # Convert to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
    # Apply threshold to get clearer text
    _, thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY | cv2.THRESH_OTSU)
    
    return img, thresh

def extract_text(image):
    """Extract text from the processed image using pytesseract"""
    # Extract text using pytesseract
    text = pytesseract.image_to_string(image)
    return text

def main():
    print("OCR Application using libcamera")
    print("Press Enter to capture an image and extract text")
    print("Press Ctrl+C to exit")
    
    try:
        while True:
            input("Press Enter to capture and process an image...")
            
            # Capture an image
            image_path = capture_image()
            print(f"Image captured: {image_path}")
            
            # Process the image
            original, processed = process_image(image_path)
            
            # Save processed image for debugging
            processed_path = "processed_" + os.path.basename(image_path)
            cv2.imwrite(processed_path, processed)
            print(f"Processed image saved as: {processed_path}")
            
            # Extract text
            text = extract_text(processed)
            
            # Print the extracted text
            print("\n--- Extracted Text ---")
            print(text)
            print("---------------------\n")
            
            # Display images (if you have a display connected)
            # This will only work if you're running the script with a display
            try:
                cv2.imshow("Original", original)
                cv2.imshow("Processed", processed)
                cv2.waitKey(0)
                cv2.destroyAllWindows()
            except:
                print("Cannot display images. Continue without display.")
                
    except KeyboardInterrupt:
        print("\nExiting...")
    finally:
        # Clean up temporary files
        try:
            os.remove("capture.jpg")
            os.remove("processed_capture.jpg")
        except:
            pass

if __name__ == "__main__":
    main()
