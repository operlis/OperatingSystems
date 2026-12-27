import socket
import threading
import time
import random

# Global variables to track service times across threads
total_service_time = 0.0
clients_served = 0
stats_lock = threading.Lock()


def handle_client(client_socket, client_address):
    global total_service_time, clients_served

    # Log handling of the client
    print(f"Handling client: {client_address}")

    # Record start time of servicing the client
    start_time = time.time()

    try:
        # Receive data from the client and log it
        request = client_socket.recv(1024).decode('utf-8')
        print(f"Received from {client_address}: {request}")

        # Simulate random processing time (0.5 - 1 second)
        processing_time = random.uniform(0.5, 1.0)
        time.sleep(processing_time)

        # Send response to the client and log it
        response = f"Hello, {client_address}. Your request '{request}' has been processed!"
        client_socket.send(response.encode('utf-8'))
        print(f"Sent to {client_address}: {response}")

        # Record end time and calculate service time
        end_time = time.time()
        service_time = end_time - start_time

        # Track total service time and number of clients served safely
        with stats_lock:
            total_service_time += service_time
            clients_served += 1
            average_service_time = total_service_time / clients_served
            print(f"Average service time after serving {clients_served} clients: {average_service_time:.4f} seconds")

    finally:
        # Close the client connection when done
        client_socket.close()


# Step 1: Implement the server
def start_server(host='127.0.0.1', port=65432):
    # Create a TCP socket and bind to host and port
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((host, port))

    # Start listening for incoming connections
    server_socket.listen()
    print(f"Server listening on {host}:{port}...")

    # Keep running in an infinite loop to accept clients
    while True:
        connection_socket, client_address = server_socket.accept()

        # Log connection establishment
        print(f"Connection from {client_address} established.")

        # Create and start a thread for each client
        client_thread = threading.Thread(
            target=handle_client,
            args=(connection_socket, client_address)
        )
        client_thread.start()


if __name__ == "__main__":
    start_server()