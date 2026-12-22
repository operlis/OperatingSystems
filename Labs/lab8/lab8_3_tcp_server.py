import socket

def start_server(host='127.0.0.1', port=65432):
    # Create a TCP/IP socket
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Bind the server to the specified host and port
    server_socket.bind((host, port))

    # Listen for incoming connections 
    server_socket.listen()

    print(f"Server listening on {host}:{port}...")

    # Accept an incoming connection from a client
    # When a client connects, this call returns a new socket object for connecting with the server (connection_socket) 
    # and the address of the client (client_address).
    # The original server socket remains open for accepting further connections from other clients.
    connection_socket, client_address = server_socket.accept()

    print(f"Connection established with {client_address}")

    # Receive data from the client
    request = connection_socket.recv(1024)  # Receive up to 1024 bytes
    print(f"Received data from client: {request.decode('utf-8')}")

    # Simulate processing (e.g., I/O operation, such as a delay)
    import time
    time.sleep(2)  # Simulate a 2-second delay

    # Send a response to the client
    response = f"Hello, {client_address}. Your request has been processed!"
    connection_socket.send(response.encode('utf-8'))

    # Close the client connection when done
    connection_socket.close()

# Start the server
start_server()
