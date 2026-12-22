
import socket

# Create server socket
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Bind server to IP address and port number
server.bind(('127.0.0.1', 12346))

# Listen for client connection
server.listen(1)

print("Chat Server is waiting for client...")

# Accept client connection
conn, addr = server.accept()

print("Client connected:", addr)

while True:
    # Receive message from client
    msg = conn.recv(1024).decode()

    if not msg:
        print("Client disconnected.")
        break

    print("Client:", msg)

    if msg.lower() == "exit":
        print("Client ended the chat.")
        break

    # Send reply from server
    reply = input("Server: ")

    conn.sendall(reply.encode())

    if reply.lower() == "exit":
        print("Server ended the chat.")
        break

# Close connection
conn.close()
server.close()

print("Chat Server closed.")
