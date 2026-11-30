import socket

s = socket.create_connection(("10.83.6.247", 9000))
s.settimeout(2)

print(s.recv(4096).decode())

for p in ["x=2", "x", "x+1", "x=3", "x"]:
    print("\nINPUT:", p)
    s.sendall((p + "\n").encode())
    try:
        print(s.recv(4096).decode())
    except socket.timeout:
        print("Timeout")

s.close()
