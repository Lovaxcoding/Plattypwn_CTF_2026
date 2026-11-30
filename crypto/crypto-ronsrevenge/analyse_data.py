
from collections import Counter

KNOWN = b"PP{"
observations = []

with open("oracle.txt") as f:
    for line in f:
        iv, ciphertext = line.strip().split(":")
        ct = bytes.fromhex(ciphertext)

        observations.append((iv, ct))

print("[+] Nombre de requêtes :", len(observations))

lengths = Counter(len(ct) for _, ct in observations)
print("[+] Longueurs des ciphertexts :", lengths)

print("\n[+] Premiers octets du keystream :")

with open("keystream_prefix.txt", "w") as out:
    for iv, ct in observations:
        prefix = bytes(
            c ^ p for c, p in zip(ct[:3], KNOWN)
        )

        out.write(f"{iv}:{prefix.hex()}\n")

        if iv in ("0,0,0", "1,0,0", "2,0,0",
                  "3,0,0", "4,0,0"):
            print(f"{iv} -> {prefix.hex()}")

print("\n[+] Résultats enregistrés dans keystream_prefix.txt")
