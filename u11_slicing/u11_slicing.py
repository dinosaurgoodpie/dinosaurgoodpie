### SLICING

# works on strings & lists >>> trying to retrieve a subset of string/list

word = "SINGAPORE" # -- string (list of chars)

var1 = word[0]
print(var1)

# i want sing
var2 = word[0:4] # -- prints a part of the list (subset)
print(var2)

# i want gap
var3 = word[3:6]
print(var3)

# i want pore
var4 = word[5:9]
print(var4)

var5 = word[-1] # --- last value
print(var5)

var6 = word[-4:]  # -- -4 to the end
print(var6)

# just like range function, can also do start stop step (skip letters)
var7 = word[::2] # -- blank at the start means from the start, blank at the end (after 1st colon) means to the end
print(var7)


### HOW TO REVERSE A WORD -- commonly used in G3 computing (check PALINDROME)
var8 = word[::-1] 
print(var8)

### check palindrome ( e.g. level, hannah, racecar are palindromes )
if word == word[::-1]:
    print(f"{word} is a palindrome. ")
else:
    print(f"{word} is not a palindrome. ")

palindromeeg = "HANNAH"
if palindromeeg == palindromeeg[::-1]:
    print(f"{palindromeeg} is a palindrome. ")
else:
    print(f"{palindromeeg} is not a palindrome. ")


##### example qn
# check that you have a valid NRIC
# first char must be alphabet S, T, F or G
# in the middle seven digits
# last char must be alphabet
# total length is 9
# validate for proper NRIC using while loop
# use .isalpha() to check for alphabet
# use .isdigit() to check for numbers

# S1234567H - pass
# S12345674
# 11234567H
# S12567H
# SSSSSSSSH
# 123456789

while True:
    nric = input("Enter a NRIC: ").upper()
    if len(nric) != 9:
        print("NRIC must be 9 characters long. ")
    elif nric[0] not in ["S","T","F","G"]: #not nric[0] == "S" or nric[0] == "T" or nric[0] == "F" ...:
        print("NRIC must start with S, T, F or G. ")
    elif not nric[1:8].isdigit():
        print("NRIC must have 7 digits in the middle. ")
    elif not nric[-1].isalpha():
        print("NRIC must end with an alphabet. ")
    else:
        print("NRIC has been accepted. ")
        break



### Types of python questions:

### Refinement of Program (10) x 2 questions

### Debugging of Program (10) x 1 question

### Development of Program (25) x 1 question

# Excel (15) x 1 question
