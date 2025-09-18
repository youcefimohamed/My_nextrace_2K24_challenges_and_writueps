import random
from art import text2art

def ask_question(question, correct_answer):
    while True:
        user_input = input(question)
        try:
            user_answer = int(user_input)
            break  
        except ValueError:
            print("The answer is an integer, please verify your answer again ! ")  

    if user_answer == correct_answer:
        print("Correct!\n")
        return True
    else:
        print("Wrong! Try again.\n")
        return False

# Question 1: Simple XOR operation
def question1(a, b):
    result = a ^ b
    print(f"* Question 1 : Calculate the result of a XOR b with a = {a} and b = {b} \n")
    if ask_question("==> a ^ b = ", result):
        return result
    else:
        quit()

# Question 2: XOR property: a XOR a = 0
def question2(a):
    result = a ^ a
    print(f"* Question 2 : Calculate a XOR a with a = {a} \n")
    if ask_question("==> a ^ a = ", result):
        return result
    else:
        quit()

# Question 3: XOR property: a XOR 0 = a
def question3(a):
    result = a ^ 0
    print(f"* Question 3 : Calculate a XOR 0 with a = {a} \n")
    if ask_question("==> a ^ 0 = ", result):
        return result
    else:
        quit()

# Question 4: XOR operation to recover original value
def question4(a, b):
    xor_ab = a ^ b
    result = xor_ab ^ b
    print(f"* Question 4 : If a XOR b = {xor_ab}, b = {b} recover the original value of a using XOR. \n")
    if ask_question("==> a = ", result):
        return result
    else:
        quit()

# Question 5: XOR encryption
def question5(message, key):
    encrypted = message ^ key
    print(f"* Question 5 : Encrypt the message m = {message} using the key k = {key} with XOR (m XOR k)\n")
    if ask_question("==> Encrypted message = ", encrypted):
        return encrypted
    else:
        quit()

# Question 6: XOR decryption
def question6(encrypted, key):
    decrypted = encrypted ^ key
    print(f"* Question 6 : Decrypt the encrypted message c = {encrypted} using the key k = {key} (c XOR k)\n")
    if ask_question("==> Decrypted message m = ", decrypted):
        return decrypted
    else:
        quit()





# Main function 
def xor_quiz():
    print(text2art("XOR CHALLENGE"))
    
    print("Welcome to the XOR challenge! Test your understanding of XOR properties with these questions.\nGood luck!\n\n")

    a = random.randint(100, 255000)
    b = random.randint(100, 255000)
    question1(a, b)
    
    a = random.randint(100, 255000)
    question2(a)
    
    a = random.randint(100, 255000)
    question3(a)
    
    a = random.randint(100, 255000)
    b = random.randint(100, 255000)
    question4(a, b)
    
    message = random.randint(10000, 10000000)
    key = random.randint(1, 255)
    question5(message, key)
    encrypted =  random.randint(10000, 1000000)
    key = random.randint(1, 255)
    question6(encrypted, key)

    print("Congratulations, you know the basics of XOR method. Let's see if you are able to solve this \n\n")

    chall="""
    def encrypt(plaintext, key):
        ciphertext = bytearray([plaintext[i] ^ key[i%len(key)] for i in range(len(plaintext))])
        return ciphertext

    flag = b"nexus{flag!}"
    key=b""
    print(f' enc =  {encrypt(flag,key)}')
    """
    enc= b'\x0f1\x19\x02@\x15"Q:\x06\x05\x07\x1aU\r (G]\x1d>\x0fd\x16(f1\x15\x13!\r\x0el\x1b\x0f\x05g\x13\x04GZ\x0f\x05\x0bP\x03\x12O\x1c'
    print(chall)
    print(rf'   enc = {enc}')



# Run the quiz
try:
    xor_quiz()
except KeyboardInterrupt:
    print("\nYou quit the challenge! Exiting...")
    quit()
