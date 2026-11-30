## Initial Foothold – Cracking the Employee Password

We obtained the `employee` account's password hash from `shadow.txt`. The hash uses the **Argon2id** algorithm with the following parameters:

- Memory: `65536` KiB
- Iterations: `3`
- Parallelism: `1`
- Version: `19`

We used **John the Ripper** to crack the hash:

```bash
john --show --format=argon2 shadow.txt
```

The password was successfully recovered:

```text
Username: employee
Password: iloveme
```

This provided our initial foothold in the challenge. With valid credentials for the `employee` account, we could proceed with local enumeration and investigate the backup infrastructure.
