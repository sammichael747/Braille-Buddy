import unittest
import time
import requests as db_rq

DB_RPI_IP = "raspberrypi.local" 

class Test_Add_Get_Push_Tests(unittest.TestCase):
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

if __name__ == "__main__":
    unittest.main()
