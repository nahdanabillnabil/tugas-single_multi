import socket
import time

HOST = '127.0.0.1'
PORT = 65432

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((HOST, PORT))
server_socket.listen()

print(f"[SERVER] Single-thread berjalan di {HOST}:{PORT}")

while True:
    conn, addr = server_socket.accept()
    print(f"[SERVER] Terhubung dengan {addr}")

    # hanya melayani 1 koneksi pada satu waktu
    data = conn.recv(1024)
    if not data:
        conn.close()
        continue

    print(f"[SERVER] Menerima data dari {addr}: {data.decode()}")
    time.sleep(2)  # simulasi proses yang lama
    conn.sendall(b"Request diproses (single-thread)")
    conn.close()
