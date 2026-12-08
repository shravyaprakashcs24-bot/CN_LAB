from socket import *
address="127.0.0.1"
port=12000

serverSocket=socket(AF_INET,SOCK_STREAM)
serverSocket.bind((address,port))
serverSocket.listen(1)

while(1):
    print("\nThe server is ready to receive")
    connectionSocket,addr=serverSocket.accept()
    sentence=connectionSocket.recv(1024).decode()
    file=open(sentence,"r")
    l=file.read(1024)
    connectionSocket.send(l.encode())
    print("\nSent contents of ",sentence)
    file.close()
    connectionSocket.close()
