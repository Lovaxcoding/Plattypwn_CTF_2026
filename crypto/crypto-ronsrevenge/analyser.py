
#!/usr/bin/env python3

from pwn import *
import time

HOST = "10.83.23.175"
PORT = 1337

context.log_level = "error"
context.timeout = 10

def main():
    io = remote(HOST, PORT)

    # Lire la bannière et attendre le premier prompt
    banner = io.recvuntil(b"IV: ")
    print(banner.decode(errors="replace"), end="")

    with open("oracle.txt", "w") as output:
        for i in range(2048):

            # Premier élément variable, les deux autres fixes
            iv = f"{i:x},0,0"

            io.sendline(iv.encode())

            # Lire le ciphertext
            ciphertext = io.recvline().strip().decode()

            if not ciphertext:
                print(f"[-] Réponse vide pour IV={iv}")
                break

            output.write(f"{iv}:{ciphertext}\n")
            output.flush()

            if i % 50 == 0:
                print(f"[+] {i}/2048 - IV={iv} - {ciphertext[:16]}...")

            # Attendre le prochain prompt
            if i != 2047:
                io.recvuntil(b"IV: ")

    io.close()
    print("[+] Collecte terminée : oracle.txt")

if __name__ == "__main__":
    main()
