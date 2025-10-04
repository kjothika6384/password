# ask the user if they want to create a password or not
#if yes,ask for password to enter the length of 12 characters or more
#generate the password
#print password random password
#if no ,exit the program

import string
import random

#class list in string modules
characters = list(string.ascii_letters + string.digits + "!@#$%^&*()")

def generate_password():
    password_length = int(input("Length of the password:"))
    random.shuffle(characters)  #shuffle the random characters or strings or digits

    password = []   # create the empty list    
   
    for x in range(password_length):    
        password.append(random.choice(characters))   #add the elements in empty list, characters 

    random.shuffle(password) #random password

    password = "".join(password)  #to cancatenate the strings
    print(password)


option = input("Do you want generate the password? (yes/no):") 

if option.lower() == "yes":
    generate_password()
elif option.lower() == "no":
    print("quit the program")
    quit()
else:
    print("Enter vaild option")

