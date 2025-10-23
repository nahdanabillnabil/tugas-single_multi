import socket
import threading
import time

HOST = '127.0.0.1'
PORT = 65433  # gunakan port berbeda dari single-thread

def handle_client(conn, addr):
    print(f"[SERVER] Terhubung dengan {addr}")
    data = conn.recv(1024)
    if not data:
        conn.close()
        return

    print(f"[SERVER] Menerima data dari {addr}: {data.decode()}")
    time.sleep(2)  # simulasi proses
    conn.sendall(b"Request diproses (multi-thread)")
    conn.close()

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((HOST, PORT))
server_socket.listen()

print(f"[SERVER] Multi-thread berjalan di {HOST}:{PORT}")

while True:
    conn, addr = server_socket.accept()
    thread = threading.Thread(target=handle_client, args=(conn, addr))
    thread.start()
