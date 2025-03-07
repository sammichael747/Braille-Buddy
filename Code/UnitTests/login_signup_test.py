import unittest
import time
import requests as db_rq

DB_RPI_IP = "raspberrypi.local" 

class Test_Login_SignUp(unittest.TestCase):
    def test_login_signup(self):
        # Correct format for email and password
        status = db_rq.post(f"http://{DB_RPI_IP}:10000/account/signUp", json = {"email": "test1@test.com", "password": "12345678"})
        self.assertEqual(status.status_code, 200) 
        time.sleep(1)

        # Incorrect format for password
        status = db_rq.post(f"http://{DB_RPI_IP}:10000/account/signUp", json = {"email": "test2@test.com", "password": "123"})
        self.assertEqual(status.status_code, 400) 
        time.sleep(1)

        # Email already in use 
        status = db_rq.post(f"http://{DB_RPI_IP}:10000/account/signUp", json = {"email": "test1@test.com", "password": "1234567890"})
        self.assertEqual(status.status_code, 400) 
        time.sleep(1)

        # Invalid format for email
        status = db_rq.post(f"http://{DB_RPI_IP}:10000/account/signUp", json = {"email": "test4", "password": "1234567890123"})
        self.assertEqual(status.status_code, 400) 
        time.sleep(1)

        # Correct login
        status = db_rq.post(f"http://{DB_RPI_IP}:10000/account/login", json = {"email": "test1@test.com", "password": "12345678"})
        self.assertEqual(status.status_code, 200) 
        time.sleep(1)

        # Incorrect login as user doesn't exist
        status = db_rq.post(f"http://{DB_RPI_IP}:10000/account/login", json = {"email": "test2@test.com", "password": "1234567890"})
        self.assertEqual(status.status_code, 400) 
        time.sleep(1)
        
        # Correct email but wrong password
        status = db_rq.post(f"http://{DB_RPI_IP}:10000/account/login", json = {"email": "varrahan@gmail.com", "password": "123456789012"})
        self.assertEqual(status.status_code, 400) 
        time.sleep(1)

if __name__ == "__main__":
    unittest.main()
