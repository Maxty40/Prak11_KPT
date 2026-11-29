import grpc
import kalkulator_pb2
import kalkulator_pb2_grpc

import time
 
with grpc.insecure_channel("localhost:50051") as channel:
    stub = kalkulator_pb2_grpc.KalkulatorStub(channel)
    for percobaan in range(3):
        try:
            r = stub.Tambah(kalkulator_pb2.TambahRequest(a=2, b=3), timeout=2.0)
            print("2 + 3 =", r.hasil)
            break
        except grpc.RpcError as e:
            if e.code() == grpc.StatusCode.UNAVAILABLE and percobaan < 2:
                jeda = 0.5 * (2 ** percobaan) # 0.5 s, lalu 1.0 s
                print(f"Server tidak tersedia, mencoba ulang dalam {jeda} s...")
                time.sleep(jeda)
            else:
                print("Gagal:", e.code(), e.details())
                break
