import unittest
from sense_hat import SenseHat
from time import sleep

class TestLED(unittest.TestCase):

    def test_snapshot_lighting(self):
        # Test that the LED matrix correctly displays all white LEDs when taking a picture
        
        sensehat = SenseHat()
        sensehat.return_value = sensehat
        white_matrix = [(255, 255, 255)] * 64  
        sensehat.set_pixels(white_matrix)
        sleep(1)
        sensehat.clear((0,0,0))

if __name__ == "__main__":
    unittest.main()
