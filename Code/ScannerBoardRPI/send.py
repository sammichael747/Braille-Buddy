import socket
import pickle

BB_RPI_IP = "raspberrypi.local" # Change to "localhost" for testing on local machine
BB_RPI_PORT = 6000 

def send(message):
    """
    Send a message to the braille board rpi
    """
    sb_rpi_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        sb_rpi_socket.connect((BB_RPI_IP, BB_RPI_PORT))
        data = pickle.dumps(message)
        sb_rpi_socket.send(data)
    except Exception as e:
        return f"Error with send: {str(e)}" 

    sb_rpi_socket.close()
