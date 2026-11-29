import socket
from framing import kirim_json, terima_json

with socket.create_connection(("127.0.0.1", 5100)) as s:
    kirim_json(s, {"op": "kali", "a": 4, "b": 5})
    print(terima_json(s)) # {'ok': True, 'hasil': 20}
    kirim_json(s, {"op": "tambah", "a": 4})
    print(terima_json(s)) # {'ok': False, 'error': 'kunci a atau b hilang'})

    print(terima_json(s))
    print(terima_json(s))
    print(terima_json(s))