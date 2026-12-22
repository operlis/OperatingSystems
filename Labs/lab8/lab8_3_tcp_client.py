import socket

def start_client(server_host='127.0.0.1', server_port=65432):
    """
    This is the client-side code. It connects to the server and sends a request.
    """
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)  # TCP socket
    client_socket.connect((server_host, server_port))  # Connect to the server
    
    # Send a request to the server
    message = "Hello, Server!"
    client_socket.send(message.encode('utf-8'))  # Send message as encoded bytes
    
    # Receive response from the server
    response = client_socket.recv(1024)  # Buffer size 1024 bytes
    print(f"Received response from server: {response.decode('utf-8')}")
    
    # Always close the socket when done
    client_socket.close()

# Start the client
start_client()
