import random

def ascii_val(s):
    d ={}
    for i in range(1000):      #ascii_value of a character
        d[chr(i)]=i
    return d[s]

def is_prime(n):                                  #function to check for primes
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True

prime_list=[]  
for i in range(100000,1000000):
    if is_prime(i):
        prime_list.append(i)                    #list of 6 digit primes

def gcd(a,b):                                   #gcd of two numbers
    if b==0:
        return a
    else:
        return gcd(b,a%b)

    
'''********************KEY GENERATION***************************'''

 
rdm_prime1 = prime_list.pop(random.randint(0,len(prime_list)-1))  
rdm_prime2 = prime_list[random.randint(0,len(prime_list)-1)]


n = (rdm_prime1)*(rdm_prime2)
et = (rdm_prime1 - 1)*(rdm_prime2 - 1)   #euler-toitient of n

print("n = ",n)

e = 3
while e<et:
    if gcd(et,e)==1:
        break
    e+=1
public = e                              #Public key
print("Public key =",public)

print("Euler's Toitient=",et) 


for k in range(1,100):
    if ((et*k)+1)%e==0:
        d= ((et*k)+1)/e
        break
    
private = int(d)                        #Private Key
print("Private key =",private)

'''********************ENCRYPTION ******************************'''

digit_count= len(str(n))
def encrypt(msg,public,n):
    M = ascii_val(msg)
    C = pow(M,public,n)
    
    cipher_count=len(str(C))
    dif = digit_count-cipher_count
    l_zero= "0"*dif
    C = (l_zero+str(C))
    return C

def encode(str,public,n):
    encrypted_list=[]
    for i in str:
        encrypted_list.append(encrypt(i,public,n))
    encoded_msg="".join(encrypted_list)
    return encoded_msg

'''******************* DECRYPTION ********************************'''

def decrypt(code,private,n):
    C = int(code.lstrip("0"))
    M = pow(C,private,n)
    return chr(M)

def decode(encoded_msg,private,n):
    digit_count = len(str(n))
    divided_list=[]
    division_size=digit_count
    for i in range(0,len(encoded_msg),division_size):
        divided_list.append(encoded_msg[i:i+division_size])
    deciphered = []
    for i in divided_list:
        deciphered.append(decrypt(i,private,n))
    decoded_msg= "".join(deciphered)
    return decoded_msg


'''******************************USER INTERFACE*****************************'''






import tkinter as tk
from socket import *
import threading
'''*************************Network***************************'''
def receive_messages():
    host = "" 
    port = 14000
    buf = 1024 
    addr = (host, port) 
    UDPSock = socket(AF_INET, SOCK_DGRAM) 
    UDPSock.bind(addr)
    while True: 
        (data, addr) = UDPSock.recvfrom(buf)
        if data == "exit": 
            break 
    UDPSock.close()
    receive_area.insert(tk.END, f"Received: {data.decode()}\n")

def send_message():
    host = "192.168.118.46"  #IP of target comp
    port = 13000
    addr = (host, port) 
    UDPSock = socket(AF_INET, SOCK_DGRAM) 
    data = send_entry.get()
    UDPSock.sendto(data.encode(), addr)
    receive_area.insert(tk.END, f"Sent: {data}\n")
    send_entry.delete(0, tk.END)
    if data == "exit": 
        UDPSock.close()
        root.quit()
def show_info_window():
    info_window = tk.Toplevel(root)
    info_window.title("Key Information")

    info_label = tk.Label(info_window, text="Information:")
    info_label.pack(pady=10)

    info_text = tk.Text(info_window, height=30, width=70)
    info_text.pack(padx=10, pady=10)

    info_text.insert(tk.END, f"Public Key = ({public},{n})\nPrivate Key = ({private},{n})")


def encrypt_message():
    entry1 = encrypt_entry.get()
    ent1 = entry1.split(',')
    encrypt_display.delete(0, tk.END)
    encrypt_display.insert(tk.END, encode(ent1[0],int(ent1[1]),int(ent1[2])))

def decrypt_message():
    entry2 = decrypt_entry.get()
    ent2 = entry2.split(',')
    decrypt_display.delete(0, tk.END)
    decrypt_display.insert(tk.END, decode(ent2[0],int(ent2[1]),int(ent2[2])))
    
'''*************************GUI********************************'''
root = tk.Tk()
root.title("Sending and receiving messages")

# Receiving area
receive_frame = tk.Frame(root)
receive_frame.pack(side=tk.LEFT, padx=10, pady=10, fill=tk.BOTH, expand=True)
receive_label = tk.Label(receive_frame, text="Messages")
receive_label.pack()
receive_area = tk.Text(receive_frame, wrap=tk.WORD)
receive_area.pack(fill=tk.BOTH, expand=True)

# Sending area
send_frame = tk.Frame(root)
send_frame.pack(side=tk.RIGHT, padx=10, pady=10, fill=tk.BOTH, expand=True)
send_label = tk.Label(send_frame, text="Send Message")
send_label.pack()
send_entry = tk.Entry(send_frame)
send_entry.pack(fill=tk.X)
send_button = tk.Button(send_frame, text="Send", command=send_message)
send_button.pack()

# Key Information
info_button = tk.Button(root, text="Key Information", command=show_info_window)
info_button.pack(pady=10)

# Encryption area
encrypt_frame = tk.Frame(root)
encrypt_frame.pack(padx=10, pady=10)
encrypt_label = tk.Label(encrypt_frame, text="Encrypt Message")
encrypt_label.pack()
encrypt_entry = tk.Entry(encrypt_frame)
encrypt_entry.pack(fill=tk.X)
encrypt_button = tk.Button(encrypt_frame, text="Encrypt", command=encrypt_message)
encrypt_button.pack()
encrypt_display = tk.Entry(encrypt_frame)
encrypt_display.pack(fill=tk.X)

# Decryption area
decrypt_frame = tk.Frame(root)
decrypt_frame.pack(padx=10, pady=10)
decrypt_label = tk.Label(decrypt_frame, text="Decrypt Message")
decrypt_label.pack()
decrypt_entry = tk.Entry(decrypt_frame)
decrypt_entry.pack(fill=tk.X)
decrypt_button = tk.Button(decrypt_frame, text="Decrypt", command=decrypt_message)
decrypt_button.pack()
decrypt_display = tk.Entry(decrypt_frame)
decrypt_display.pack(fill=tk.X)
#Format
additional_info_frame = tk.Frame(root)
additional_info_frame.pack(padx=10, pady=10)
additional_info_label = tk.Label(additional_info_frame, text="Format to enter")
additional_info_label.pack()
additional_info_text = tk.Text(additional_info_frame, height=10, width=50)
additional_info_text.pack()
additional_info_text.insert(tk.END, 'In the encrypt and decrypt tabs enter the information in format "Cipher/Plain text, public/private key, n", seperated by commas\n')


# Start receiving messages in a separate thread
threading.Thread(target=receive_messages, daemon=True).start()

root.mainloop()

