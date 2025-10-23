import socket
import threading
import time

HOST = '127.0.0.1'
PORT = 65432

def send_request(i):
    try:
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client_socket.connect((HOST, PORT))
        message = f"Request ke-{i}"
        client_socket.sendall(message.encode())
        response = client_socket.recv(1024)
        print(f"[CLIENT] Balasan: {response.decode()}")
        client_socket.close()
    except:
        print(f"[CLIENT] Gagal mengirim request ke-{i}")

start_time = time.time()

# kirim 10 request secara bersamaan (walau server single-thread)
threads = []
for i in range(10):
    t = threading.Thread(target=send_request, args=(i+1,))
    t.start()
    threads.append(t)

for t in threads:
    t.join()

print(f"\nWaktu total eksekusi: {time.time() - start_time:.2f} detik")
