

import socket
from loguru import logger

c = socket.socket()

c.connect(("localhost",9999))
name = input("Enter The Server Name : ")
c.send(bytes(name,encoding="utf-8"))
c.close()