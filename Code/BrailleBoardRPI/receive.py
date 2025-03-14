import socket
import json
import pickle

decode_data = None

def receive():
    """
    Loop forever waiting until data received from socket
    """
    bb_rpi_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM) 
    bb_rpi_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1) 
    bb_rpi_socket.bind(('0.0.0.0', 6000)) 
    bb_rpi_socket.listen(1) 

    print("Braille Board ready, waiting for connections...") # For debugging will remove late

    while True:
        connection_socket, connection_address = bb_rpi_socket.accept() 

        print(f"Connection from {connection_address}") # For debugging will remove late

        try:
            data = b'' 
            while True:
                piece = connection_socket.recv(8192)
                if not piece:
                    break
                data += piece  
            decoded_data = pickle.loads(data)
            if isinstance(decoded_data, str):
                print("Learning Mode Message") # For debugging will remove late
            elif isinstance(decoded_data, list) and len(decoded_data) >= 1:
                if decoded_data[0] == [[True, True], [True, True], [True, True]]:
                    decoded_data.pop(0)
                    print("Start Learning Mode") # For debugging will remove late
                else:
                    print("Start Reading Mode") # For debugging will remove late
            print(f"Data received: {decoded_data}\n") # For debugging will remove late
        except Exception as e:
            return f"Error with receive: {str(e)}" 

        connection_socket.close()

def getData() -> list[list[bool]]:
    if (decode_data):
        temp = decoded_data
        decoded_data =None
    return temp


if __name__ == "__main__":
    data = receive()