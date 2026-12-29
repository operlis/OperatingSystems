import socket
import multiprocessing
import time


# Step 2: Implement the TCP Client
class TCPClient:
    def __init__(self, server_host='127.0.0.1', server_port=65432):
        # Initialize client socket and server details
        self.server_host = server_host
        self.server_port = server_port
        self.client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)  # TCP socket

    def connect(self):
        # Connect to the server
        self.client_socket.connect((self.server_host, self.server_port))
        print(f"Connected to server at {self.server_host}:{self.server_port}")

    def send_request(self, message):
        # Send a message to the server
        self.client_socket.send(message.encode('utf-8'))  # Send message as encoded bytes
        print(f"Sent request to server: {message}")

    def receive_response(self):
        # Receive the server's response and return it
        response = self.client_socket.recv(1024)  # Buffer size 1024 bytes
        decoded_response = response.decode('utf-8')
        print(f"Received response from server: {decoded_response}")
        return decoded_response

    def close(self):
        # Close the connection
        self.client_socket.close()
        print("Connection closed.")


# Step 3: Simulate Multiple Clients with Multiprocessing
def run_client(client_id):
    # Create a TCPClient and send a request with client_id
    client = TCPClient()
    start_time = time.time()

    client.connect()
    message = f"Client {client_id} request"
    client.send_request(message)
    client.receive_response()

    end_time = time.time()
    client.close()

    round_trip_time = end_time - start_time
    print(f"Client {client_id} round-trip time: {round_trip_time:.4f} seconds")


def run_multiple_clients(num_clients=5):
    # Use multiprocessing to create and start multiple clients
    processes = []
    for client_id in range(1, num_clients + 1):
        p = multiprocessing.Process(target=run_client, args=(client_id,))
        processes.append(p)
        p.start()

    # Wait for all processes to finish using join()
    for p in processes:
        p.join()


if __name__ == "__main__":
    run_multiple_clients(5)