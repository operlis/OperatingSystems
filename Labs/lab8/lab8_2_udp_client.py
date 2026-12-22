import socket

# Step 1: Create a UDP socket
# AF_INET for IPv4 and SOCK_DGRAM for UDP (datagram)
client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Step 2: Define the server's address (localhost and port)
# The client will communicate with the server running on the local machine (127.0.0.1) at port 12345
server_address = ('localhost', 12345)

# Step 3: Send data to the server
message = "Hello, Server!"
# The client sends a message to the server using the sendto() method, specifying the server's address
# encode() is used to convert the string message into bytes before sending to the server
client_socket.sendto(message.encode(), server_address)

# Step 4: Receive the server's response
# The client will wait for a response from the server. The server’s reply is received here.
data, server = client_socket.recvfrom(1024)

print(f"Received response from server: {data.decode()}")

# Step 5: Close the client socket
client_socket.close()
