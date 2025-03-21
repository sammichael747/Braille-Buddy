import io
import time
import unittest
from unittest.mock import patch
from flask import session
import sys
import os
import io

code_dir_webeserver_rpi = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "WebServer")
sys.path.append(os.path.abspath(code_dir_webeserver_rpi))
from app import app, braille_test_data, boolean_matrix_conversion

class TestRoutes(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_home(self):
        """Test Home route"""
        with self.app.session_transaction() as sess:
            sess["logged_in"] = True
        response = self.app.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Welcome to Braille Buddy", response.data)

    def test_learning_mode(self):
        """Test Learning Mode route"""
        with self.app.session_transaction() as sess:
            sess["logged_in"] = True
        response = self.app.get("/learning")
        self.assertEqual(response.status_code, 200)

    def test_reading_mode(self):
        """Test Reading Mode route"""
        with self.app.session_transaction() as sess:
            sess["logged_in"] = True
        response = self.app.get("/reading")
        self.assertEqual(response.status_code, 200)

    def test_file_upload_valid(self):
        """Test file upload with valid file type"""
        data = {"file": (io.BytesIO(b"Some data"), "test.txt")}
        response = self.app.post("/upload", data=data, content_type="multipart/form-data")
        self.assertEqual(response.status_code, 200)

    def test_file_upload_invalid(self):
        """Test file upload with invalid file type"""
        data = {"file": (io.BytesIO(b"Some data"), "test.pdf")}
        response = self.app.post("/upload", data=data, content_type="multipart/form-data")
        self.assertEqual(response.status_code, 400)
        self.assertIn(b"File upload error", response.data)

    def test_braille_test_data(self):
        """Test Braille Test Data generation"""
        with app.test_request_context():
            message = braille_test_data()
            self.assertIsInstance(message, list)
            self.assertEqual(len(session["chars"]), 10)
            self.assertEqual(session["index"], 0)
            self.assertEqual(session["score"], 0)

    def test_boolean_matrix_conversion(self):
        """Test Boolean Matrix Conversion"""
        chars = "HELLO"
        result = boolean_matrix_conversion(chars, 1)
        self.assertIsInstance(result, list)
        self.assertEqual(len(result), 5)
        self.assertIsInstance(result[0], list)

    def test_check_answer_correct(self):
        """Test checking correct answer for test"""
        with patch('app.send_to_bb_rpi') as mock_send, \
            patch('app.db_rq.post') as mock_post:
            
            with self.app.session_transaction() as sess:
                sess["chars"] = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J"]
                sess["index"] = 0
                sess["score"] = 0
                sess["email"] = "hamnah@gmail.com"
                sess["start_time"] = time.time()

            response = self.app.post('/submit', data={'char': 'A'})
            self.assertEqual(response.status_code, 200)
            self.assertIn(b"Submit Answer", response.data)

            # Check session within session_transaction after the request
            with self.app.session_transaction() as sess:
                self.assertEqual(sess["score"], 1)

            mock_send.assert_called_with("next")
            mock_post.assert_not_called()

    def test_check_answer_incomplete(self):
        """Test checking answer with incomplete test"""
        with patch('app.send_to_bb_rpi') as mock_send, \
             patch('app.db_rq.post') as mock_post:
            
            with self.app.session_transaction() as sess:
                sess["chars"] = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J"]
                sess["index"] = 1
                sess["score"] = 1
                sess["email"] = "hamnah@gmail.com"
                sess["start_time"] = time.time()

            response = self.app.post('/submit', data={'char': 'B'})
            self.assertEqual(response.status_code, 200)
            self.assertIn(b"Submit Answer", response.data)
            self.assertNotIn(b"Score: 1", response.data)
            mock_send.assert_called_with("next")
    
    @patch("app.db_rq.post")
    def test_user_signup_success(self, mock_post):
        """Test successful user signup"""
        mock_post.return_value.status_code = 200  # Fake successful response
        
        response = self.app.post('/credentials', data={
            "email": "test@example.com",
            "password": "TestPass123",
            "option": "sign_up"
        })

        self.assertEqual(response.status_code, 200)

    @patch("app.db_rq.post")
    def test_login_incorrect_credentials(self, mock_post):
        """Test Login with incorrect credentials"""
        mock_post.return_value.status_code = 400
        response = self.app.post("/credentials", data={"email": "hamnah@gmail.com", "password": "wrongpass", "option": "login"})
        self.assertEqual(response.status_code, 400)
        self.assertIn(b"Incorrect login", response.data)
    
    @patch("app.db_rq.post")
    def test_login_correct_credentials(self, mock_post):
        """Test Login with correct credentials"""
        mock_post.return_value.status_code = 200
        response = self.app.post("/credentials", data={"email": "hamnah@gmail.com", "password": "test123", "option": "login"})
        self.assertEqual(response.status_code, 200)

    @patch("app.db_rq.post")
    def test_change_password_invalid(self, mock_post):
        """Test Password change with correct old password"""
        mock_post.return_value.status_code = 400

        # Set up the session to simulate a logged-in user
        with self.app.session_transaction() as sess:
            sess["logged_in"] = True  # Simulate the user being logged in
            sess["email"] = "hamnah@gmail.com"  # Set the email of the logged-in user
            sess['password'] = 'test1234'

        # Send a POST request to change the password
        response = self.app.post("/password/change", data={
            "email": "hamnah@gmail.com",
            "old_password": "wrongpass",  # Correct old password
            "new_password": "newpass123"
        })

        # Check the response
        self.assertEqual(response.status_code, 400)
        self.assertIn(b"Incorrect password", response.data)
        
    @patch("app.db_rq.post")
    def test_change_password_valid(self, mock_post):
        """Test Password change with correct old password"""
        mock_post.return_value.status_code = 200

        # Set up the session to simulate a logged-in user
        with self.app.session_transaction() as sess:
            sess["logged_in"] = True  # Simulate the user being logged in
            sess["email"] = "hamnah@gmail.com"  # Set the email of the logged-in user
            sess['password'] = 'test1234'

        # Send a POST request to change the password
        response = self.app.post("/password/change", data={
            "email": "hamnah@gmail.com",
            "old_password": "test1234",  # Correct old password
            "new_password": "newpass123"
        })

        # Check the response
        self.assertEqual(response.status_code, 200)


if __name__ == "__main__":
    unittest.main()