import socket, threading, time
 
srv = socket.socket()
srv.bind(("127.0.0.1", 5200)); srv.listen()
 
def layani():
    conn, _ = srv.accept()
    time.sleep(0.3)               # beri waktu kedua pesan tiba
    while True:
        d = conn.recv(8)
        if not d:
            break
        print("recv ->", d)
 
threading.Thread(target=layani, daemon=True).start()
c = socket.create_connection(("127.0.0.1", 5200))
c.sendall(b"PESAN-PERTAMA")
c.sendall(b"PESAN-KEDUA")
c.close()
time.sleep(1)
