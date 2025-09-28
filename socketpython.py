

import socket
from loguru import logger
import threading


def handle_response(c,addr):
    logger.debug(f"Handle response")
    name = c.recv(1024).decode()
    logger.debug(f"Conneced {addr} of {name}")
    c.send(bytes(f"Welcome Talha Afridi",encoding="utf-8"))
    c.close()

s = socket.socket()
logger.debug(f"Scoket Created!!")
s.bind(("localhost",9999))
s.listen(3)
logger.debug(f"Wait for connection...")

while True:
    
    c,addr  = s.accept()
    threading.Thread(target=handle_response,args=[c,addr]).start()
    