import socket
import threading
 
HOST, PORT = "127.0.0.1", 5000
 
def tangani_klien(conn, addr):
    print(f"[+] Terhubung: {addr}")
    with conn:
        while True:
            data = conn.recv(1024)
            if not data:              # klien menutup koneksi
                break
            pesan = data.decode("utf-8")
            print(f"    dari {addr[1]}: {pesan}")
            conn.sendall(f"ECHO: {pesan}".encode("utf-8"))
    print(f"[-] Terputus: {addr}")
 
def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((HOST, PORT))
        server.listen()
        print(f"Server mendengarkan di {HOST}:{PORT}")
        while True:
            conn, addr = server.accept()
            threading.Thread(target=tangani_klien,
                             args=(conn, addr), daemon=True).start()
 
if __name__ == "__main__":
    main()
