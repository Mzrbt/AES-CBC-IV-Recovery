#!/usr/bin/python3
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
import base64

BLOCK_SIZE = AES.block_size

### Read input files ###
plaintext_raw = open('assets/plaintext.txt', 'rb').read()
ciphertext_b64 = open('assets/ciphertext_b64.txt', 'r').read()
key_b64 = open('assets/key_b64.txt', 'r').read()

### Decode base64 inputs ###
ciphertext = base64.b64decode(ciphertext_b64.strip())
key = base64.b64decode(key_b64.strip())

### Validate inputs ###
if len(key) not in (16, 24, 32):
    raise ValueError(f"Invalid AES key length: {len(key)} bytes (must be 16, 24 or 32)")
if len(ciphertext) == 0 or len(ciphertext) % BLOCK_SIZE != 0:
    raise ValueError(f"Invalid ciphertext length: {len(ciphertext)} bytes (must be a non-zero multiple of {BLOCK_SIZE})")

### Prepare plaintext (strip trailing newlines that text editors may add) ###
plaintext_bytes = plaintext_raw.rstrip(b'\r\n')
plaintext_padded = pad(plaintext_bytes, BLOCK_SIZE)

### Extract first blocks ###
p0 = plaintext_padded[:BLOCK_SIZE]
c0 = ciphertext[:BLOCK_SIZE]

### Decrypt first ciphertext block using AES-ECB ###
cipher = AES.new(key, AES.MODE_ECB)
decrypted_c0 = cipher.decrypt(c0)

### Recover IV: in AES-CBC, C0 = AES_encrypt(P0 XOR IV), so IV = AES_decrypt(C0) XOR P0 ###
iv = bytes(a ^ b for a, b in zip(decrypted_c0, p0))

### Display recovered IV ###
print(f"IV (hex)    : {iv.hex()}")
print(f"IV (base64) : {base64.b64encode(iv).decode()}")
print(f"IV (ascii)  : {''.join(chr(b) if 32 <= b < 127 else '.' for b in iv)}")
try:
    print(f"IV (text)   : {iv.decode('utf-8')}")
except UnicodeDecodeError:
    print(f"IV (raw)    : {iv}")

### Verify by decrypting the full ciphertext with recovered IV ###
cipher_cbc = AES.new(key, AES.MODE_CBC, iv)
decrypted_full = unpad(cipher_cbc.decrypt(ciphertext), BLOCK_SIZE)

if decrypted_full == plaintext_bytes:
    print("\n[OK] Verification successful — decrypted text matches plaintext.")
else:
    print("\n[FAIL] Verification failed — decrypted text does NOT match plaintext.")
    print(f"  Expected : {plaintext_bytes}")
    print(f"  Got      : {decrypted_full}")