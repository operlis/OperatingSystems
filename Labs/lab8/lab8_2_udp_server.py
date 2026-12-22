import socket

# Step 1: Create a UDP socket
# AF_INET specifies that we are using IPv4, and SOCK_DGRAM indicates that we're using UDP (datagram)
server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Step 2: Bind the socket to an address and port
# 'localhost' refers to the local machine, which resolves to IP address 127.0.0.1 (loopback address)
# The server listens for incoming data on port 12345
server_socket.bind(('localhost', 12345))  # IP and port to bind the server socket

print("Server is listening on port 12345...")

# Step 3: Receive data from clients
while True:
    # The server will wait here for data to arrive. It will receive data in chunks of 1024 bytes.
    data, client_address = server_socket.recvfrom(1024)  # Receiving data from the client

    # decode() is used to convert the received byte data into a string
    print(f"Received message: {data.decode()} from {client_address}")

    # Step 4: Send a reply back to the client
    # The server sends a message back to the client (same client address it received data from)
    # encode() is used to convert the string message into bytes before sending
    response_message = "Message received"
    server_socket.sendto(response_message.encode(), client_address)

# Step 5: Close the socket (In a real-world application, this would be done after server shutdown)
# server_socket.close()
