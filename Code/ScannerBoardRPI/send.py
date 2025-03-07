import socket
import pickle

BB_RPI_IP = "127.0.0.1"  # Will adjust to hostname after with needed library installed
BB_RPI_PORT = 5555 # Will adjust to proper port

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

if __name__ == "__main__":
    while True:
        # Simulate button and send dummy data on button press (Will remove some later)
        user_input = input("Press \"enter\" to take the photo") 
        message = [[True, False], [True, False], [True, False]] 
        send(message)
        print("Photo Taken") 