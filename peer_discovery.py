import socket 
import time
import threading

HOST = "127.0.0.1"
PORT = 9999
BC_ADD = "255.255.255.255"
NAME = input("Enter user name: ")
TCP_PORT = "12345"
STATUS = "Online"

sock = socket.socket(family=socket.AF_INET, type=socket.SOCK_DGRAM)
sock.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
sock.bind(("", PORT))

def discovery_request():
    msg = f"PRS|{NAME}|{TCP_PORT}|{STATUS}".encode()
    while True:
        sock.sendto(msg, (BC_ADD, PORT))
        time.sleep(3)

def discovery_reply():
    while True:
        packet = sock.recvfrom(1024)
        if packet:
            data, addr = packet
            data = data.decode("utf-8").split('|')
            if len(data) != 4 or data[0] != "PRS":
                continue
            peer_name, peer_port, peer_status = data[1:]
            if peer_name == NAME:
                continue

            print(f"{peer_name} is online on port {peer_port}!")

threading.Thread(target=discovery_reply, daemon=True).start()
threading.Thread(target=discovery_request, daemon=True).start()


            