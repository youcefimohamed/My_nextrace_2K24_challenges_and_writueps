from Crypto.Util.number import getPrime, inverse, GCD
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

# Question 1: Calculate n
def question1(p, q):
    n = p * q
    print(f"* Question 1 : Calculate n ( public key ) with p = {p} and q = {q} \n  NOTE : p and q are prime numbers\n")
    if ask_question("==> n = ", n):
        return n
    else:
        quit()

# Question 2: Calculate phi(n)
def question2(p, q):
    phi_n = (p - 1) * (q - 1)
    print(f"* Question 2 : Calculate phi(n)  with p = {p} and q = {q} \n")
    if ask_question("==> phi(n) =  ", phi_n):
        return phi_n
    else:
        quit()

# Question 3: Choose the public exponent e
def question3():
    e = 65537  # Commonly used value
    print(f"* Question 3 : Write the most common public exponent (e) \n  NOTE : Public exponent (e) is coprime with phi(n) where (e)  is the public key\n")
    if ask_question("==> e = ", e):
        return e
    else:
        quit()

# Question 4: Calculate the modular inverse d
def question4(e, phi_n):
    d = inverse(e, phi_n)
    print(f"* Question 4 : Calculate the private key (d) with e = {e} , phi(n) = {phi_n} \n")
    if ask_question("==>  d = ", d):
        return d
    else:
        quit()

# Question 5: Encryption
def question5(m, e, n):
    c = pow(m, e, n)
    print(f"* Question 5 : Encrypt the message m = {m} using the public key (e = {e} , n = {n} )\n")
    if ask_question("==>  c = ", c):
        return c
    else:
        quit()

# Question 6: Decryption
def question6(c, d, n):
    m = pow(c, d, n)
    print(f"* Question 6 : Decrypt the encrypted message c = {c} using the private key (d = {d} , n = {n} )\n")
    if ask_question("==> Decrypted message m = ", m):
        return m
    else:
        quit()

# Main function 
def rsa_quiz():



    
    print(text2art("NEXUS"))
    
    print("In the world of CTFs, security, and cryptography, your skills are put to the test!!\nGet ready for some exciting questions about the RSA cryptosystem. If you answer them all correctly. Let’s see your performance, G00D LUCK!\n\n")

    # Execute the questions
    p = getPrime(8) 
    q = getPrime(8)
    question1(p, q)
    
    p = getPrime(8) 
    q = getPrime(8)
    phi_n = question2(p, q)
    
    e = question3()
    
    d = question4(e, phi_n)
    
    p = getPrime(8) 
    q = getPrime(8)
    n=p*q
    m = random.randint(100,1000) 
    question5(m, e, n)
    
    c = random.randint(100,10000)
    p = getPrime(8) 
    q = getPrime(8)
    n=p*q
    question6(c, d, n)

    print("Congratulations, you will receive a +1 in the TD!\n")
    print('FLAG : nexus{Br4v0!_n0w_Y0u_Kn0w_h0w_RSA_w0rks}')

# Run the quiz
try:
    rsa_quiz()
except KeyboardInterrupt:
    print("\nExiting the challenge!")
    quit()
