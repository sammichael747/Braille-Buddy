import sys
import os
import unittest
import time
from unittest.mock import patch, MagicMock

code_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "ScannerBoardRPI")
sys.path.append(os.path.abspath(code_dir))

from send import send 

DB_RPI_IP = "raspberrypi.local" 

class Test_Scanner_Braille_Send(unittest.TestCase):
    @patch("socket.socket")
    def test_scanner_braille_send(self, socket):
        for i in range(3):

            if i == 0:
                message = [[True, False], [True, False], [True, False]]
            elif i == 1: 
                message = [[[True, True], [True, True], [True, True]], [[True, True], [True, True], [True, True]]]
            elif i == 2: 
                message = [[[False, False], [False, False], [False, False]], [[False, False], [False, False], [False, False]], [[False, False], [False, False], [False, False]]]

            sb_rpi_socket = MagicMock()
            socket.return_value = sb_rpi_socket

            # Call the function
            send(message)

            # Make sure connect was called
            sb_rpi_socket.connect.assert_called_once_with((DB_RPI_IP, 6000))

            # Confirm send worked
            self.assertTrue(sb_rpi_socket.send.called)

            time.sleep(1)

if __name__ == "__main__":
    unittest.main()
