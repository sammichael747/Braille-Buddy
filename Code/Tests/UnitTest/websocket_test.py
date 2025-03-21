import sys
import os
import unittest
import time
from unittest.mock import patch, MagicMock

code_dir_bb_rpi = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "WebServer")
code_dir_sb_rpi = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "ScannerBoardRPI")
sys.path.append(os.path.abspath(code_dir_bb_rpi))
sys.path.append(os.path.abspath(code_dir_sb_rpi))

from app import send_to_bb_rpi 
from send import send 

DB_RPI_IP = "localhost" # Run tests on local machine instead of different communicating device

class Test_Webserver_Braille_Send(unittest.TestCase):          
    @patch("socket.socket")
    def test_webserver_braille_send(self, socket):
        for i in range(5):
            if i == 0:
                message = [[True, False], [True, False], [True, False]]
            elif i == 1: 
                message = [[[True, True], [True, True], [True, True]], [[True, True], [True, True], [True, True]]]
            elif i == 2: 
                message = [[[False, False], [False, False], [False, False]], [[False, False], [False, False], [False, False]], [[False, False], [False, False], [False, False]]]
            elif i == 3: 
                message = "next"
            elif i == 4: 
                message = "complete"

            ws_rpi_socket = MagicMock()
            socket.return_value = ws_rpi_socket

            # Call the function
            send_to_bb_rpi(message)

            # Make sure connect was called
            ws_rpi_socket.connect.assert_called_once_with((DB_RPI_IP, 6000))

            # Confirm send worked
            self.assertTrue(ws_rpi_socket.send.called)

            time.sleep(1)
            
    @patch("socket.socket")
    def test_send_to_bb_pi(self, socket):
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
