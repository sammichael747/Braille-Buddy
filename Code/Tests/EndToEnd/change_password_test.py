import unittest
import time
import requests as db_rq

DB_RPI_IP = "raspberrypi.local" 

class Test_Change_Password(unittest.TestCase):
    def test_change_password(self):
        # Create account to test
        status = db_rq.post(f"http://{DB_RPI_IP}:10000/account/signUp", json = {"email": "test@new.com", "password": "abcdefgh"})
        self.assertEqual(status.status_code, 200) 
        time.sleep(1)

        # Incorrect password
        status = db_rq.post(f"http://{DB_RPI_IP}:10000/account/changePassword", json = {"email": "test@new.com", "password": "12345678", "newPassword": "1234567890"})
        self.assertEqual(status.status_code, 400) 
        time.sleep(1)

        # Same passwords
        status = db_rq.post(f"http://{DB_RPI_IP}:10000/account/changePassword", json = {"email": "test@new.com", "password": "abcdefgh", "newPassword": "abcdefgh"})
        self.assertEqual(status.status_code, 400) 
        time.sleep(1)

        # Invalid new password
        status = db_rq.post(f"http://{DB_RPI_IP}:10000/account/changePassword", json = {"email": "test@new.com", "password": "abcdefgh", "newPassword": "4"})
        self.assertEqual(status.status_code, 400) 
        time.sleep(1)

        # Proper change
        status = db_rq.post(f"http://{DB_RPI_IP}:10000/account/changePassword", json = {"email": "test@new.com", "password": "abcdefgh", "newPassword": "1234567890"})
        self.assertEqual(status.status_code, 200) 
        time.sleep(1)

if __name__ == "__main__":
    unittest.main()
