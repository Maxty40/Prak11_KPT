import socket
 
HOST, PORT = "127.0.0.1", 5000
 
with socket.create_connection((HOST, PORT)) as s:
    while True:
        teks = input("Pesan (kosong = keluar): ")
        if not teks:
            break
        s.sendall(teks.encode("utf-8"))
        print("Balasan:", s.recv(1024).decode("utf-8"))
