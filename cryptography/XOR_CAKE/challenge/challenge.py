import os
import random
from Crypto.Util.number import bytes_to_long, long_to_bytes ,getPrime
def xor_bytes(a, b):
    return bytes(x ^ y for x, y in zip(a, b))

flag = "nexus{fake_flag}"

def encrypted_flags(flag):

    n=getPrime(254)
    flag_bytes = flag.encode()
    enc_flags = []
    
    for _ in range(2024):
        enc_flags.append(os.urandom(len(flag_bytes)))
    
    last_flag = flag_bytes
    
    for enc_flag in enc_flags:
        last_flag = xor_bytes(last_flag, enc_flag)
    
    enc_flags.append(last_flag)

    problem = bytes_to_long(enc_flags[1446]) % n 
    enc_flags[1446] = long_to_bytes(problem)

    with open("encrypted_flags.txt", "w") as f:
        f.write(f"{n}\n")
        for  enc_flag in enc_flags:
            f.write(f"{enc_flag.hex()}\n")
    

encrypted_flags(flag)



