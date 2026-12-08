
# A school has a new computer network. 
# The following program allows students to create 
# a username and password to log onto the network.


#======================================================
# Task 1.1
# Edit the program so that it checks to see 
# if the username entered exists in the list.
# If it does not exist in the list, it must store the username in the list.
# If it does exist in the list, the program must loop 
# until a username is entered that does not already exist in the list.
# [4]
#------------------------------------------------------
list_username = ["StudentNo1", "JaneJones", "ABC123"]
while True:
    username = input("Please enter a username: ")
    if username in list_username:
        print(f"{username} already exists.")
    if not username in list_username: 
        list_username.append(username)
        print(f"{username} accepted.")
        break

while True:
    password = input("Please enter a password: ")
    if len(password) < 8:
        print("Your password must be at least 8 characters in length.")
    else:
        print("Your password is accepted.")
        break
    
# AAAAAA1BB
# .isdigit() / .isalpha()
#======================================================
# Edit your program so that it checks if the password:
# ·        is at least 8 characters in length

# The program should loop until the password 
# fulfils all the three requirements.

# Use suitable input and output messages.
# [6]
#--------------------------------------------------------

