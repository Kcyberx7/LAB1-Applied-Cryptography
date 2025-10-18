import base64

# Step 1: Base64 ciphertext
b64_cipher = "Jw0KBlIMAEUXHRdFKyoxVRENEgkPEBwCFkQ="

# Step 2: Decode Base64 to bytes
cipher_bytes = base64.b64decode(b64_cipher)

# Step 3: Passphrase from Step 2
key = b"secure"  # convert string to bytes

# Step 4: XOR decryption
plaintext_bytes = bytearray()
for i, b in enumerate(cipher_bytes):
    plaintext_bytes.append(b ^ key[i % len(key)])

# Step 5: Convert bytes to string
plaintext = plaintext_bytes.decode('utf-8', errors='ignore')
print("Decrypted message:", plaintext)
