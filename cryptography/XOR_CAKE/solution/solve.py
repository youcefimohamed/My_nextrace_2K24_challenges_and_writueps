from Crypto.Util.number import bytes_to_long, long_to_bytes


def decrypt_flag(enc_flags):
    last_flag = enc_flags[-1]
    
    for enc_flag in enc_flags[:-1]:
        last_flag = xor_bytes(last_flag, enc_flag)
    if  b"nexus{" in last_flag : 
        print(last_flag)
    else :
        pass

        
def xor_bytes(a, b):
    return bytes(x ^ y for x, y in zip(a, b))


with open("encrypted_flags.txt", "r") as f:
    n = int(f.readline().strip())
    enc_flags = [bytes.fromhex(line.strip()) for line in f]
    


for i in range(1000) :
    fix_problem = n * i + bytes_to_long(enc_flags[1446]) #  a = b % c  ==>  b = c * i + a  
    enc_flags[1446] = long_to_bytes(fix_problem)
    decrypt_flag(enc_flags)


    

