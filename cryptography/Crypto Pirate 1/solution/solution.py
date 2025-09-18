
def encrypt(plaintext, key):
    ciphertext = bytearray([plaintext[i] ^ key[i%len(key)] for i in range(len(plaintext))])
    return ciphertext

enc = b'\x0f1\x19\x02@\x15"Q:\x06\x05\x07\x1aU\r (G]\x1d>\x0fd\x16(f1\x15\x13!\r\x0el\x1b\x0f\x05g\x13\x04GZ\x0f\x05\x0bP\x03\x12O\x1c'
hint = b'nexus{}'
enc_xor_format_flag = encrypt(enc,hint).decode()
key = enc_xor_format_flag[0:6]+ enc_xor_format_flag[-1]

print("flag" , encrypt(enc,key.encode()))