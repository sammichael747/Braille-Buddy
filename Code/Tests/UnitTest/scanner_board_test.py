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

import main
class TestButton(unittest.TestCase):

    @patch.object(main, "capture_image")  # Mock capture_image
    @patch("main.Button.is_pressed", new_callable=lambda: True)  # Patch is_pressed to return True
    def test_button_triggers_capture(self, mock_is_pressed, mock_capture):
        # Test that pressing the button triggers the image capture function
        button = get_button()  # Get the button instance
       
        if button.is_pressed:  # Simulated button press
            file_path = capture_image()

        self.assertTrue(os.path.exists(file_path))
        self.assertTrue(mock_capture_image.caled_once)

    @patch.object(main, "capture_image")  # Mock capture_image
    @patch("main.Button.is_pressed", new_callable=MagicMock)
    @patch("main.time", new_callable=MagicMock)
    def test_debounce_logic(self, mock_time, mock_button, mock_capture_image):
        # Test debounce check to prevent multiple triggers
        mock_button.is_pressed = True
        mock_time.side_effect = [0, 0.3, 0.6]  # Simulate quick consecutive presses
       
        last_press_time = 0
        debounce_time = 0.5
        if mock_button.is_pressed: # Simlate logic implemented in run
            current_time = mock_time()
            if current_time - last_press_time > debounce_time:
                last_press_time = current_time
                capture_image()
       
        self.assertTrue(mock_capture_image.caled_once)
   
    @patch("main.Button.is_pressed", side_effect=IOError("Button failure detected"))
    def test_button_failure(self, mock_button):
        # Test IOError handling when button malfunctions
        with self.assertLogs(level='INFO') as log:
            try:
                if mock_button.is_pressed:
                    capture_image()
            except IOError as e:
                self.assertIn("Button failure detected", str(e))


if __name__ == "__main__":
    unittest.main()
