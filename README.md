# AES-CBC IV Recovery

Recover the Initialization Vector (IV) from AES-CBC encrypted data when the plaintext, ciphertext, and key are known.

## How it works

In AES-CBC mode, the first ciphertext block is computed as:

```
C₀ = AES_encrypt(P₀ ⊕ IV)
```

If we know `C₀`, `P₀`, and the key, we can reverse the process:

```
IV = AES_decrypt(C₀) ⊕ P₀
```

The script decrypts the first ciphertext block using AES-ECB, then XORs the result with the first plaintext block to recover the IV. It also verifies the result by decrypting the full ciphertext with the recovered IV.

## Requirements

- Python 3.6+
- [pycryptodome](https://pypi.org/project/pycryptodome/)

## Setup

```bash
git clone https://github.com/Mzrbt/AES-CBC-IV-Recovery.git
cd AES-CBC-IV-Recovery
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Usage

Place your input files in the `assets/` directory:

| File | Format | Description |
|---|---|---|
| `plaintext.txt` | Raw text | The known plaintext |
| `ciphertext_b64.txt` | Base64 | The ciphertext (PKCS#7 padded, AES-CBC encrypted) |
| `key_b64.txt` | Base64 | The AES key (16, 24, or 32 bytes) |

Then run:

```bash
python3 solver.py
```

### Example

With the following inputs:

| File | Content |
|---|---|
| `plaintext.txt` | `Hello World!` |
| `key_b64.txt` | `MTIzNDU2Nzg5MGFiY2RlZg==` |
| `ciphertext_b64.txt` | `10ZGUEkeP1R+I1UfZrwZhA==` |

```
$ python3 solver.py
IV (hex)    : 5375706572536563726574495621212121
IV (base64) : U3VwZXJTZWNyZXRJViEhIQ==
IV (ascii)  : SuperSecretIV!!!
IV (text)   : SuperSecretIV!!!

[OK] Verification successful — decrypted text matches plaintext.
```

## Project structure

```
├── assets/
│   ├── ciphertext_b64.txt   # Base64-encoded ciphertext
│   ├── key_b64.txt          # Base64-encoded AES key
│   └── plaintext.txt        # Known plaintext
├── solver.py                # IV recovery script
├── requirements.txt
├── LICENSE
└── README.md
```

## License

[MIT](LICENSE) — Marin Jabet
