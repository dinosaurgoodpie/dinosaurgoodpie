### Conditions -- True or False values


# num1 = 200
# num2 = 100
# if num1 > num2:
#     print("num1 is bigger! :)")
# elif num1 == num2: # write == to check whether there is equality in the values, = is to assign a value to a variable/smth else
#     print("num1 is equal to num2! ")
# else: 
#     print("num2 is bigger! :)")



### Write a simple password program
# password = "passme"
# userpw = input("Enter your password: ")
# if password == userpw:
#     print("Access granted!")
# else: 
#     print("Access denied.")



### Create a quiz for students (3 Math questions)

# 1) how to generate a random number
import random
score = 0
numqn = int(input("How many questions do you want? "))
for i in range(numqn):
    rannum1 = random.randint(10, 100) # -- randint is a random integer (therefore no need for int())
    rannum2 = random.randint(10, 100)
    answer = int(input(f"What is {rannum1} + {rannum2}? "))
    if answer == rannum1 + rannum2:
        print("Correct! :)")
        score += 1 ### score = score + 1
    else:
        print("Wrong!!! :(")
    
print(f"Your score is: {score} / {numqn}")
if score == numqn:
    print("Good Job! ")
else:
    print("You could've done better...")
