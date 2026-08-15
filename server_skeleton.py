#!/usr/bin/env python
"""
EEE3093S -- Practical 1, Part 1: Minimal Web Server (skeleton)

Complete the sections marked #Fill in start / #Fill in end.
Each location may require one or more lines of code.
"""

from socket import *
import sys  # In order to terminate the program

serverSocket = socket(AF_INET, SOCK_STREAM)  # Prepare a server socket
#Fill in start
# Bind the socket to an address/port, then start listening for connections.
#Fill in end
serverSocket.bind(('', 6790))
serverSocket.listen(1)

while True:
    # Establish the connection
    print('Ready to serve...')
    connectionSocket, addr = serverSocket.accept()

    try:
        message = connectionSocket.recv(1024).decode()
        filename = message.split()[1]
        f = open(filename[1:])

        outputdata = f.read()

        # Send one HTTP header line into socket
        #Fill in start
        #Fill in end
        connectionSocket.send("HTTP/1.1 200 OK\r\n\r\n".encode())

        # Send the content of the requested file to the client
        for i in range(0, len(outputdata)):
            connectionSocket.send(outputdata[i].encode())
        connectionSocket.send("\r\n".encode())

        connectionSocket.close()

    except IOError:
        # Send response message for file not found
        #Fill in start
        #Fill in end

       connectionSocket.send("HTTP/1.1 404 Not Found\r\n\r\n".encode())
       connectionSocket.send("<html><body><h1>404 not Found</h1></body></html>\r\n".encode())
       connectionSocket.close()
        # Close client socket
        #Fill in start
        #Fill in end

serverSocket.close()
sys.exit()  # Terminate the program after sending the corresponding data
