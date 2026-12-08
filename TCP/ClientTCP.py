from socket import *
address="127.0.0.1"
port=12000

clientSocket=socket(AF_INET,SOCK_STREAM)
clientSocket.connect((address,port))

sentence=input("\nEnter file name: ")
clientSocket.send(sentence.encode())
filecontents=clientSocket.recv(1024).decode()

print("\nFrom server: ")
print(filecontents)
clientSocket.close()
