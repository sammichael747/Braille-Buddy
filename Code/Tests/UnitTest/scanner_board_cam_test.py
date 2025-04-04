import unittest
from unittest.mock import patch, MagicMock
import sys
import os

# Create directories to store raw images and post-processed images
if not os.path.exists("images"):
     os.makedirs("images")
     print("Images directory created.")

if not os.path.exists("processed_images"):
     os.makedirs("processed_images")
     print("Processed Images directory created.")
     
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../ScannerBoardRPI")))

from main import capture_image

class TestCamera(unittest.TestCase):

    def test_camera_capture(self):
        # Test that the camera captures an image and saves it with the expected filename format
        
        # Mock the timestamp for filename
        mock_datetime = "2025-03-20_12-00-00" 
        
        # Format filename
        filename = f"image_{mock_datetime}.jpg"
        
        output_filepath, output_filename = capture_image(filename)
        
        # Ensure camera capture method was called with the expected filename
        self.assertEqual(output_filepath, "images/image_2025-03-20_12-00-00.jpg")
        
    def test_image_saved(self):
        # Test that the captured image is successfully saved in the images directory
        
        # Mock the timestamp for filename
        mock_datetime = "2025-03-20_12-00-00" 
        
        # Format filename
        filename = f"image_{mock_datetime}.jpg"

        output_filepath, output_filename = capture_image(filename)
        self.assertTrue(os.path.exists(output_filepath))  

    def test_image_type(self):
        # Test that the captured image is a jpg file type

        # Mock the timestamp for filename
        mock_datetime = "2025-03-20_12-00-00" 
        
        # Format filename
        filename = f"image_{mock_datetime}.jpg"
        
        output_filepath, output_filename = capture_image(filename)

        self.assertTrue(output_filepath.endswith(".jpg"))  

if __name__ == "__main__":
    unittest.main()
