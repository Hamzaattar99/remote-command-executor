import sys
import socket
import threading
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QTextEdit, QPushButton, QLineEdit


host = socket.gethostbyname(socket.gethostname())
port  = 4455

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((host, port))
server.listen()

client_socket = None

class ServerGUI(QWidget):
    def __init__(self):
        super().__init__()
        
        self.setWindowTitle("Remote Command Executor")
        
        
        # ================== Dark Mode ==================
        self.setStyleSheet("""
            QWidget {
                background-color: #121212;
                color: #ffffff;
                font-size: 14px;
            }

            QTextEdit {
                background-color: #1e1e1e;
                border: 1px solid #333;
            }

            QLineEdit {
                background-color: #1e1e1e;
                border: 1px solid #333;
                padding: 5px;
            }

            QPushButton {
                background-color: #2c2c2c;
                border: 1px solid #444;
                padding: 6px;
            }

            QPushButton:hover {
                background-color: #3a3a3a;
            }
        """)
        # =============================================
        
        
        
        
        
        self.layout = QVBoxLayout()
        
        self.output = QTextEdit()
        self.output.setReadOnly(True)
        
        self.input = QLineEdit()
        
        self.send_btn = QPushButton("Send Command")
        
        self.send_btn.clicked.connect(self.send_command)
        
        self.layout.addWidget(self.output)
        self.layout.addWidget(self.input)
        self.layout.addWidget(self.send_btn)
        
        self.setLayout(self.layout)




        threading.Thread(target= self.accept_client , daemon= True).start() 


    def accept_client(self):
        global client_socket
        client_socket, addr = server.accept()
        self.output.append(f"Client connected: {addr}")
    
    
    
    
    def send_command(self):
        global client_socket
        command = self.input.text()
    
    
        if client_socket:
            client_socket.send(command.encode('utf-8'))
        
            result = client_socket.recv(4096).decode('utf-8')
        
            self.output.append(f">{command}")
            self.output.append(result)
            self.input.clear()
        
        

app = QApplication(sys.argv)
window = ServerGUI()
window.show()
sys.exit(app.exec_())