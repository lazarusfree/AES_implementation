# AES ECB Encryption Report

## 1. Implementation Process

We implemented the solution in Python using the `pycryptodome` cryptographic library. The program is stored in [aes_ecb_demo.py](C:/Users/REZZA/Documents/New%20project/aes_ecb_demo.py). It encrypts the message:

`This is a confidential document!`

The implementation process was:

1. Define the plaintext message.
2. Generate a random key for each AES variant using Python's `secrets.token_bytes()`:
   - 16 bytes for AES-128
   - 24 bytes for AES-192
   - 32 bytes for AES-256
3. Pad the plaintext to a multiple of AES's 16-byte block size using PKCS#7 padding.
4. Encrypt the padded plaintext with AES in ECB mode.
5. Print the keys and ciphertexts in hexadecimal format.
6. Run a small timing benchmark to compare the average encryption time for each key size on the local machine.

ECB mode was used because it was required by the task. However, ECB has an important security weakness: identical plaintext blocks produce identical ciphertext blocks under the same key. This means it leaks structural patterns in the data and is not recommended for real-world confidential systems. In practice, secure modes such as CBC with random IVs, GCM, or ChaCha20-Poly1305 are preferred.

## 2. Ciphertext Outputs

The following values were generated from one execution of the program using fresh random keys.

### AES-128

- Key: `9e094a9f7010cdf4c4cdbd795c7f06fa`
- Ciphertext (hex): `8683c662e18a1374fa9a760fdd438667aca768e0de6b73e7bc9e6e3e82631df88427459c4c8eba1af4c95959aa2005ae`

### AES-192

- Key: `a4c83bac4a6182535a93ea99543eff13607387f288a566f3`
- Ciphertext (hex): `17b9825bb49177fa9e2174ec7a542d98f0776929d2c120bc2b7db772ff9778dba0fa6b2570f787fe4f8a438e8f840a39`

### AES-256

- Key: `350625d880a71f2d094e9cd24bab3a2b06082180a70ae9eb45a5e2b2de64854a`
- Ciphertext (hex): `81e290a972164ccf7c4724360cbeaa8de763c65606b073f568f4ceec13770aabb0d57dfe2387f32c71b0ea4f32765f18`

## 3. Practical Analysis

### AES-128

AES-128 uses a 128-bit key and is still considered very secure against classical brute-force attacks. Exhaustive search over `2^128` keys is computationally infeasible with current technology. Under a quantum attacker using Grover's algorithm, the effective security is often discussed as dropping from `2^128` to about `2^64` operations in an idealized model, which is why some organizations prefer longer keys for long-term protection.

In practice, AES-128 is usually the fastest of the three variants because it uses the fewest rounds. In the local benchmark, it averaged about `2.146 microseconds` per encryption for the padded message. That makes it a strong choice when high performance matters, such as:

- TLS session encryption
- VPN traffic
- mobile applications
- embedded systems with limited resources

### AES-192

AES-192 uses a 192-bit key and offers a higher security margin than AES-128, though it is less commonly used in mainstream deployments. A classical brute-force attack would require `2^192` possibilities, which is far beyond feasibility. Against a quantum attacker using Grover's algorithm, the rough idealized search cost is commonly described as about `2^96`.

Its performance is slightly slower than AES-128 because it uses more rounds and a longer key schedule. In the benchmark, it averaged about `2.326 microseconds` per encryption. AES-192 may be suitable for:

- government or institutional systems needing a larger security margin
- long-lived encrypted archives
- environments where policy requires something stronger than AES-128 but compatibility with AES is desired

### AES-256

AES-256 uses a 256-bit key and provides the strongest brute-force resistance among the three variants. Classical brute-force would require `2^256` key attempts, making it the strongest choice for long-term confidentiality. Under a quantum model with Grover's algorithm, it is often described as retaining about `2^128` effective search complexity, which is still extremely strong.

The tradeoff is performance. AES-256 uses the most rounds, so it is generally slower and has a somewhat larger key schedule overhead. In the benchmark, it averaged about `3.042 microseconds` per encryption, making it the slowest of the three on this machine. AES-256 is well suited for:

- highly sensitive financial or medical data
- government and defense data
- long-term storage encryption
- post-quantum transition planning where a larger symmetric security margin is preferred

## 4. Comparison Summary

All three AES versions are secure for modern use when applied correctly. For most general-purpose applications, AES-128 gives an excellent balance of security and speed. AES-192 provides an intermediate option but is less commonly chosen in practice. AES-256 is the strongest and best for long-term or highly sensitive protection, though it is slightly slower.

The most important practical lesson from this exercise is that mode selection matters as much as key length. Even AES-256 can be weakened operationally if ECB mode is used, because ECB reveals patterns in the plaintext. Therefore, while this implementation satisfies the assignment requirements, ECB should not be used for protecting real confidential documents.
