### Introduction: print()
# print("hello my name is zhi ning")
# print("lalala")
# print("bababa")
# mr david wants to eat pizza

### Variables
# name = "Zhi Ning"
# hobby = "football"
# print(name + " likes " + hobby)
# title = input("What is thy title? ")
# name = input("What is thy name? ")
# command = input("What is thy command? ")
# print(title + "" + name + " issues the royal decree to " + command)


# Type casting -- very important (so type of ___ don't conflict)
### types:
# 1) String (str)
# 2) Integer (int)
# 3) Float 

#simple addition program
# num1 = int(input("Type the first number: ")) # -- conversion to int
# num2 = int(input("Type the second number: "))
# num3 = num1 + num2
# print(str(num1) + " + " + str(num2) + " = " + str(num3)) # --- bad, slow and inefficent

# ## string formatting (so ___ don't conflict)
# print(num1, "+", num2, "=", num3) # -- simple way, not recommended
# print("{} + {} = {}".format(num1, num2, num3)) #-- G3 Computing Syllabus
# print(f"{num1} + {num2} = {num3}") #-- Fast, Recommended & standard way









x = 4


if x == 5:
    print("Yes")
    x = 6
    

print(x)
