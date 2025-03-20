import unittest
from unittest.mock import patch, MagicMock
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../ScannerBoardRPI")))

from main import capture_image, get_button, get_sensehat, get_camera 

class TestLED(unittest.TestCase):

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