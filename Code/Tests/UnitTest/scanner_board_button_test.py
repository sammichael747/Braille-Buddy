import unittest
from unittest.mock import patch, MagicMock
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../ScannerBoardRPI")))

from main import capture_image, get_button, get_sensehat, get_camera 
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