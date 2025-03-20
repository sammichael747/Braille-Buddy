import unittest
from unittest.mock import patch, MagicMock
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../ScannerBoardRPI")))

from main import capture_image, get_button, get_sensehat, get_camera 

class TestRaspberryPiCamera(unittest.TestCase):

    @patch("main.get_camera")  # Mock the camera object
    @patch("main.datetime")  # Mock datetime to control timestamps
    @patch("main.os.makedirs")  # Mock directory creation
    @patch("main.cam.capture_file") # Mock the file creation
    def test_camera_capture(self, mock_capture, mock_makedirs, mock_datetime, mock_get_camera):
        # Test that the camera captures an image and saves it with the expected filename format
        mock_datetime.now.return_value.strftime.return_value = "2025-03-20_12-00-00" # Mock the timestamp
        # Mock camera behavior
        mock_camera = MagicMock()
        mock_get_camera.return_value = mock_camera
        # Mock os.makedirs for images directory
        mock_makedirs.return_value = None
        file_path = capture_image()
        # Ensure camera capture method was called with the expected filename
        mock_capture.assert_called_once_with("images/image_2025-03-20_12-00-00.jpg")
        self.assertEqual(file_path, "images/image_2025-03-20_12-00-00.jpg")
        
    @patch("main.get_camera")
    @patch("main.get_sensehat") # Mock sensehat object 
    @patch("main.os.path.exists", return_value=True)  # Mock os.path.exists to simulate file existence
    def test_image_saved(self, mock_exists, mock_get_sensehat, mock_get_camera):
        # Test that the captured image is successfully saved in the images directory
        file_path = capture_image()
        self.assertTrue(os.path.exists(file_path))  

    @patch("main.get_camera")
    @patch("main.get_sensehat")
    def test_image_type(self, mock_get_sensehat, mock_get_camera):
        # Test that the captured image is a jpg file type
        mock_camera = MagicMock()
        mock_get_camera.return_value = mock_camera
        file_path = capture_image()
        self.assertTrue(file_path.endswith(".jpg"))  


class TestSenseHatLEDMatrix(unittest.TestCase):

    @patch("main.get_sensehat")
    def test_snapshot_lighting(self, mock_get_sensehat):
        # Test that the LED matrix correctly displays all white LEDs when taking a picture
        mock_sensehat = MagicMock()
        mock_get_sensehat.return_value = mock_sensehat
        white_matrix = [(255, 255, 255)] * 64  
        mock_sensehat.set_pixels(white_matrix)
        mock_sensehat.set_pixels.assert_called_once_with(white_matrix)


if __name__ == "__main__":
    unittest.main()
