import unittest
import time
import requests as db_rq

DB_RPI_IP = "localhost" # Changed to localhost for testing database application on local machine

class TestDatabase(unittest.TestCase):
    def test_add_get_push_tests(self):
        # Create account to test
        status = db_rq.post(f"http://{DB_RPI_IP}:10000/account/signUp", json = {"email": "test@abc.com", "password": "12345678"})
        self.assertEqual(status.status_code, 200) 
        time.sleep(1)

        # Add test
        status = db_rq.post(f"http://{DB_RPI_IP}:10000/data/addEntry", json = {"email": "test@abc.com", "score": 8, "duration": 10})
        self.assertEqual(status.status_code, 200) 
        time.sleep(1)

        # Add test
        status = db_rq.post(f"http://{DB_RPI_IP}:10000/data/addEntry", json = {"email": "test@abc.com", "score": 5, "duration": 20})
        self.assertEqual(status.status_code, 200) 
        time.sleep(1)

        # Invalid add test to no user
        status = db_rq.post(f"http://{DB_RPI_IP}:10000/data/addEntry", json = {"email": "abc@abcs.com", "score": 8, "duration": 10})
        self.assertEqual(status.status_code, 400) 
        time.sleep(1)

        # Invalid get test to no user
        status = db_rq.get(f"http://{DB_RPI_IP}:10000/data/tests?email=abc@abcs.com")  
        self.assertEqual(status.status_code, 400) 
        time.sleep(1)

        # Valid get
        status = db_rq.get(f"http://{DB_RPI_IP}:10000/data/tests?email=test@abc.com")  
        self.assertEqual(status.status_code, 200) 
        time.sleep(1)

        # Invalid push as no user
        status = db_rq.post(f"http://{DB_RPI_IP}:10000/data/upload?email=abc@abcs.com")
        self.assertEqual(status.status_code, 400) 
        time.sleep(1)

        # Valid Push to
        status = db_rq.post(f"http://{DB_RPI_IP}:10000/data/upload?email=test@abc.com")
        self.assertEqual(status.status_code, 200) 
        time.sleep(1)
    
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
    test_cases: TestDatabase = TestDatabase()
    test_cases.test_add_get_push_tests()
    test_cases.test_login_signup()
    test_cases.test_change_password()
    print("All tests passed")
