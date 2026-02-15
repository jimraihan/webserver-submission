# import socket module
from socket import *
import sys

def webServer(port=13331):
    serverSocket = socket(AF_INET, SOCK_STREAM)
    serverSocket.bind(("", port))
    serverSocket.listen(1)

    while True:
        print("Ready to serve...")
        connectionSocket, addr = serverSocket.accept()

        try:
            message = connectionSocket.recv(1024).decode()
            filename = message.split()[1]

            f = open(filename[1:], "rb")
            body = f.read()
            f.close()

            header = "HTTP/1.1 200 OK\r\n"
            header += "Content-Type: text/html\r\n"
            header += "Content-Length: " + str(len(body)) + "\r\n"
            header += "\r\n"

            response = header.encode() + body
            connectionSocket.sendall(response)
            connectionSocket.close()

        except:
            body = "<html><body><h1>404 Not Found</h1></body></html>"
            header = "HTTP/1.1 404 Not Found\r\n"
            header += "Content-Type: text/html\r\n"
            header += "Content-Length: " + str(len(body)) + "\r\n"
            header += "\r\n"

            response = header.encode() + body.encode()
            connectionSocket.sendall(response)
            connectionSocket.close()


if __name__ == "__main__":
    webServer(13331)

