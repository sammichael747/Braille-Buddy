import pytest
from unittest.mock import patch
from flask import session
import time
import sys
import os
import io

code_dir_webeserver_rpi = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "WebServer")
sys.path.append(os.path.abspath(code_dir_webeserver_rpi))

from app import app, boolean_matrix_conversion, braille_test_data

@pytest.fixture
def client():
    app.config["TESTING"] = True
    app.config["SECRET_KEY"] = "test_secret"
    with app.test_client() as client:
        with app.app_context():
            yield client

# Test Home route
def test_home(client):
    with client.session_transaction() as sess:
        sess["logged_in"] = True  # Simulate a logged-in user

    response = client.get("/")
    assert response.status_code == 200
    assert b"Welcome to Braille Buddy" in response.data  # Check a known string

# Test Learning Mode route
def test_learning_mode(client):
    with client.session_transaction() as sess:
        sess["logged_in"] = True
    response = client.get("/learning")
    assert response.status_code == 200

# Test Reading Mode route
def test_reading_mode(client):
    with client.session_transaction() as sess:
        sess["logged_in"] = True
    response = client.get("/reading")
    assert response.status_code == 200

# Test file upload with valid file type
def test_file_upload_invalid(client):
    data = {
        "file": (io.BytesIO(b"Some data"), "test.txt")  # Invalid file type
    }
    response = client.post("/upload", data=data, content_type="multipart/form-data")
    assert response.status_code == 200

# Test file upload with invalid file type
def test_file_upload_invalid(client):
    data = {
        "file": (io.BytesIO(b"Some data"), "test.pdf")  # Invalid file type
    }
    response = client.post("/upload", data=data, content_type="multipart/form-data")
    assert response.status_code == 400
    assert b"File upload error" in response.data 

# Test Braille Test Data generation
def test_braille_test_data():
    with app.test_request_context():
        message = braille_test_data()
        assert isinstance(message, list)
        assert len(session["chars"]) == 10
        assert session["index"] == 0
        assert session["score"] == 0

# Test Boolean Matrix Conversion
def test_boolean_matrix_conversion():
    chars = "HELLO"
    result = boolean_matrix_conversion(chars, 0)
    assert isinstance(result, list)
    assert len(result) == 2
    assert isinstance(result[0], list)

# Test checking correct answer for test
def test_check_answer_correct(client):
    with patch('app.send_to_bb_rpi') as mock_send, \
         patch('app.db_rq.post') as mock_post:

        # Set up session data
        with client.session_transaction() as sess:
            sess["chars"] = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J"]
            sess["index"] = 0
            sess["score"] = 0
            sess["email"] = "hamnah@gmail.com"
            sess["start_time"] = time.time()

        # Simulate a correct answer for the first question
        response = client.post('/submit', data={'char': 'A'})

        # Assert the correct response (it should return the braille_test.html)
        assert response.status_code == 200
        assert b"Submit Answer" in response.data  # Form should still be present

        # Check if the score increased by 1
        with app.app_context():
            assert session["score"] == 1

        # Ensure send_to_bb_rpi was called with "next"
        mock_send.assert_called_with("next")

        # Ensure that the mock post request was not called (test not complete yet)
        mock_post.assert_not_called()

# Test checking correct answer for test
# def test_check_answer_end_test(client):
#     with patch('app.send_to_bb_rpi') as mock_send, \
#          patch('app.db_rq.post') as mock_post:

#         # Set up session data
#         with client.session_transaction() as sess:
#             sess["chars"] = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J"]
#             sess["index"] = 9 # last question
#             sess["score"] = 0
#             sess["email"] = "hamnah@gmail.com"
#             sess["start_time"] = time.time()

#         # Simulate a correct answer for the first question
#         response = client.post('/submit', data={'char': 'J'})

#         # Assert the correct response (it should return the braille_test.html)
#         assert response.status_code == 200
#         assert b"You received a score of 1/10!" in response.data  # Score should be displayed
#         assert b"Test Duration" in response.data  # Duration should be displayed


#         # Ensure that the mock post request was not called (test not complete yet)
#         mock_post.assert_not_called()
#         assert mock_post.call_args[1]['json']["score"] == 1  # Check score

#         # Ensure send_to_bb_rpi was called with "complete"
#         mock_send.assert_called_with("complete")

# Test checking answer with incomplete test (still questions left)
def test_check_answer_incomplete(client):
    with patch('app.send_to_bb_rpi') as mock_send, \
         patch('app.db_rq.post') as mock_post:

        # Set up session data for incomplete test
        with client.session_transaction() as sess:
            sess["chars"] = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J"]
            sess["index"] = 1  # Not the last question
            sess["score"] = 1
            sess["email"] = "hamnah@gmail.com"
            sess["start_time"] = time.time()

        # Simulate a correct answer for the second question
        response = client.post('/submit', data={'char': 'B'})

        # Assert that the response is for the incomplete test (form still exists)
        assert response.status_code == 200
        assert b"Submit Answer" in response.data  # Form should still be present
        assert b"Score: 1" not in response.data  # Score should not be shown if test is incomplete

        # Ensure send_to_bb_rpi was called with "next"
        mock_send.assert_called_with("next")

# Test Login with correct credentials
# def test_login_correct_credentials(client):
#         """Test login with correct email and password"""
#         # Simulate the login form submission with correct credentials
#         response = client.post('/credentials', data={
#             'email': 'hamnah@gmail.com',
#             'password': 'test1234',
#             'option': 'login'
#         })
        
#         # Check if login was successful (i.e., redirected to home or some page)
#         assert response.status_code == 200
#         assert b'Welcome' in response.data

# Test Login with incorrect credentials
def test_check_credentials_login_invalid(client):
    response = client.post("/credentials", data={"email": "hamnah@gmail.com", "password": "wrongpass", "option": "login"})
    assert response.status_code == 400
    assert b"Incorrect login" in response.data

# Test Password change with incorrect old password
def test_change_password_invalid(client):
    with client.session_transaction() as sess:
        sess["email"] = "hamnah@gmail.com"
        sess["password"] = "correctpass"
    response = client.post("/password/change", data={"old_password": "wrongpass", "new_password": "newpass123"})
    assert response.status_code == 400
    assert b"Incorrect password" in response.data

# # Test Password change with correct old password
# def test_change_password_valid(client):
#     with client.session_transaction() as sess:
#         sess["email"] = "hamnah@gmail.com"
#         sess["password"] = "test1234"

#     # Change password
#     response = client.post("/password/change", data={
#         "old_password": "test1234",
#         "new_password": "newpass1234"
#     })
#     assert response.status_code == 200