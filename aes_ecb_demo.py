from __future__ import annotations

from binascii import hexlify
from secrets import token_bytes
from time import perf_counter

from Crypto.Cipher import AES
from Crypto.Util.Padding import pad


MESSAGE = "This is a confidential document!"
BLOCK_SIZE = 16
BENCHMARK_ITERATIONS = 50000


def encrypt_ecb(message: str, key: bytes) -> bytes:
    cipher = AES.new(key, AES.MODE_ECB)
    padded = pad(message.encode("utf-8"), BLOCK_SIZE)
    return cipher.encrypt(padded)


def benchmark_ecb(key: bytes, message: str, iterations: int = BENCHMARK_ITERATIONS) -> float:
    cipher = AES.new(key, AES.MODE_ECB)
    padded = pad(message.encode("utf-8"), BLOCK_SIZE)

    start = perf_counter()
    for _ in range(iterations):
        cipher.encrypt(padded)
    end = perf_counter()

    return (end - start) / iterations * 1_000_000


def main() -> None:
    variants = {
        "AES-128": 16,
        "AES-192": 24,
        "AES-256": 32,
    }

    print(f"Plaintext: {MESSAGE}")
    print()

    for name, key_size in variants.items():
        key = token_bytes(key_size)
        ciphertext = encrypt_ecb(MESSAGE, key)

        print(name)
        print(f"Key ({key_size} bytes): {hexlify(key).decode()}")
        print(f"Ciphertext (hex): {hexlify(ciphertext).decode()}")
        print(f"Average encryption time: {benchmark_ecb(key, MESSAGE):.3f} microseconds")
        print()


if __name__ == "__main__":
    main()
