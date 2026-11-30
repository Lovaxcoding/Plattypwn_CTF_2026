
#!/usr/bin/env python3
from pwn import *
import time

HOST = "10.83.23.175"
PORT = 1337

context.log_level = "error"
context.timeout = 15

axes = {
    "axis0": lambda i: f"{i:x},0,0",
    "axis1": lambda i: f"0,{i:x},0",
    "axis2": lambda i: f"0,0,{i:x}",
}

for name, make_iv in axes.items():

    if name == "axis0":
        continue  # Déjà collecté dans oracle.txt

    print(f"\n[+] Collecte {name}")

    io = remote(HOST, PORT)
    io.recvuntil(b"IV: ")

    with open(f"{name}.txt", "w") as out:

        for i in range(2048):
            iv = make_iv(i)

            io.sendline(iv.encode())
            ciphertext = io.recvline().strip().decode()

            if len(ciphertext) != 104:
                print(f"[-] Réponse incorrecte à {iv}: {ciphertext}")
                break

            out.write(f"{iv}:{ciphertext}\n")

            if i % 100 == 0:
                print(f"[+] {i}/2048")

            if i != 2047:
                io.recvuntil(b"IV: ")

    io.close()

print("\n[+] Collecte terminée")
