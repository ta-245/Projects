'''
Author: Tide Adewunmi [tidea21@vt.edu]
ECE 5485 -- Networks and Protocols I
Due: Sept 27, 2026

Program link: http://127.0.0.1:7007/simple_hello_project1.html
Test link: http://localhost:8000/simple_hello_project1.html

'''

import os
# import socket module
from socket import *
import sys  # In order to terminate the program

## TODO: Step 1&2
# Prepare a server socket
serverSocket = socket(AF_INET, SOCK_STREAM) # AF_INET --> IPv4 Protocols; SOCK_STREAM --> TCP

#ServerSocket acts as welcoming door, not client connection door.
# Assign a PORT number

# Using loopback address to avoid VPN issues
# (VPN should not be an issue as it can change/block you IP and stop connection from working)
ip_addr = "127.0.0.1"
port = 7007 # between 1024 and 65,000 (>1024 and < 65,000)


# Bind it to the specific address and port
serverSocket.bind((ip_addr, port))
serverSocket.listen() # Listens to requests from the client

while True:
    # Establish the connection between the 2 specific end points (server & client)
    print('Ready to serve...')

    # a new socket dedicated to the client [connectionSocket] with client's address (addr)
    connectionSocket, addr = serverSocket.accept()
    print(f"Connected to client: {addr}") # IP address and unique port number for every individual connection

    ## TODO: Send and receive HTTP messages.
    try:
        message = connectionSocket.recv(1024).decode()

        # If message has no text [message is empty or len(message) == 0], it closes the connection.
        if not message.strip():
            connectionSocket.close()
            # print("Connection closed")
            continue

        # print(f'Message: {message.split()}') # GET
        filename = message.split()[1]
        # print(f'Message: {message.split()}')  # GET
        # print(f'filename: {filename}.')
        # print(f'List of characters in filename: {len(filename)}.')
        # print(f'List of words in filename: {[n for n in filename.split()]}.')
        f = open(filename[1:])

        outputdata = f.read() # simple_hello_project1.html
        # print(f'Connected: {outputdata}') # '<HTML> ...</HTML>

        # Send one HTTP header line into socket
        connectionSocket.send('HTTP/1.1 200 OK\r\n'.encode())
        print(f"GET HTTP/1.1 200 OK: {filename}")

        # Send the content of the requested file to the client
        for i in range(0, len(outputdata)):
            connectionSocket.send(outputdata[i].encode())
        connectionSocket.send("\r\n".encode())
        print("Connection closing...\r\n")
        connectionSocket.close() # Close the connection

    except IOError:
        # Send response message for file not found
        connectionSocket.send('HTTP/1.1 404 Not Found!\r\n\r\n'.encode())

        # File is not available in my system so display error response page.
        file_not_found_response = """<!DOCTYPE html>
                                   <html>
                                   <head>
                                        <title>404 Not Found</title>
                                   </head>
                                   <body>
                                        <h1>Error Code: 404 Not Found!</h1>
                                        <p> <b>Error Code Explanation:</b> Nothing matches the given URL in current directory!</p>
                                        <p><b>Advice:</b> <i>Locate file (or create file), add file to current directory and try again! </i></p>
                                   </body>
                                   </html>"""

        connectionSocket.send(f'{file_not_found_response}\r\n\r\n'.encode())
        print(f'Error: 404 Not Found! File Not Found!')
        print("Connection closing...\r\n")
        
        # Close client socket
        connectionSocket.close()

serverSocket.close()
sys.exit()  # Terminate the program after sending the corresponding data
