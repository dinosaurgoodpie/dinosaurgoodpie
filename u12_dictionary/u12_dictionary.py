### DICTIONARY

# menu = {"Spaghetti":15.95, "Hamburger":7.90, "Coke":4.50, "Mushroom Soup":5.70, "Fries":6.00, "Waffles": 9.00} ### curly brackets is dictionary ### -- the one on the left is key (string or integer), the one on the right is the value (anything)

# ### pull the value based on the key
# price_ham = menu["Hamburger"]
# print(price_ham)

# # change the value of a key
# menu["Spaghetti"] = 25.95 # capital letter sensitive (if it is "spaghetti" it will add key "spaghetti" )
# print(menu)

# # add a key/value pair into dictionary (same as changing value of key)
# menu["Pizza"] = 45.88
# print(menu)

# # delete a key/value pair from dictionary
# del menu["Hamburger"]
# print(menu)

# # loop through a dictionary
# for food in menu:
#     # print(food)
#     print(f"{food} : ${menu[food]}")

# check existence in dictionary
# choice = input("What would you like to eat today? ")
# if choice in menu:
#     print(f"{choice} will cost ${menu[choice]}.")
# else:
#     print(f"Our apologies, we do not sell {choice}.")


# keep asking customer until customer say stop
# keep a tally of what the customer order in total
# # show itemised receipt with total

# menu = {"spaghetti":15.95, "hamburger":7.90, "coke":2.50, "mushroom Soup":5.70, "fries":6.00, "waffles": 9.00}
# order = {}
# total = 0
# while True:
#     choice = input("What would you like to eat today? ").lower()
#     # print(choice)
#     if choice in menu:
#         # print("lalalaa")
#         choice2 = input(f"{choice} will cost ${menu[choice]}. Do you want it? ").lower()
#         if choice2 == "yes":
#             print(f"You have ordered {choice}.")
#             order[choice] = menu[choice]
#             choice3 = input("Is that all? ").lower()
#             if choice3 == "yes":
#                 print("Thank you! Your order is:")
#                 for choice in order:
#                     print(f"{choice}: ${menu[choice]}")
#                     total += menu[choice]
#                 print(f"Your total will be ${total}.")
#                 break
#     else:
#         print(f"Our apologies, we do not sell {choice}.")



# # Your order is:
# Spaghetti: $15.95
# Spaghetti: $15.95
# Spaghetti: $15.95
# Spaghetti: $15.95

# Total: $XX.XX






#------------------------------------------------------------
# Exercise 1: Count Up
# Print numbers from 1 to 5 using a while loop.
# Example Output: 1 2 3 4 5
#------------------------------------------------------------
# output = 0
# while output < 6:
#     output += 1
#     print(output, end=" ")





#------------------------------------------------------------
# Exercise 2: Count Down
# Print numbers from 10 down to 1 using a while loop.
# Example Output: 10 9 8 ... 1
#------------------------------------------------------------
# output = 10
# while output > 0:
#     output -= 1
#     print(output + 1, end=" ")







#------------------------------------------------------------
# Exercise 3: Even Numbers Until N
# Ask for an integer N. Print all even numbers from 2 up to N inclusive.
# Sample Input: 12
# Example Output: 2 4 6 8 10 12
#------------------------------------------------------------
# N = int(input("Enter an integer N: "))
# output = 2
# while output <= N:
#     print(output, end=" ")
#     output += 2





#------------------------------------------------------------
# Exercise 4: Summation with While
# Calculate the sum of numbers 1 to 100.
# Example Output: 5050
#------------------------------------------------------------
# total = 0
# number = 1
# while number <= 100:
#     total += number
#     number += 1
# print(total)



#------------------------------------------------------------
# Exercise 5: Multiplication Table
# Ask for an integer x. Print its first 10 multiples in "x * i = value" format.
# Sample Input: 7
# Example Output:
# 7 * 1 = 7
# 7 * 2 = 14
# 7 * 3 = 21
#------------------------------------------------------------
# x = int(input("Enter an integer x: "))
# i = 1
# while i <= 10:
#     print(f"{x} x {i} = {x * i}")
#     i += 1



#------------------------------------------------------------
# Exercise 6: While True + break 
# Repeatedly ask for integers and add them to a total.
# Stop when user enters "END" (case-insensitive).
# Print total after stopping.
# Sample Inputs: 10, 20, 5, END
# Example Output: Total = 35
#------------------------------------------------------------
# total = 0
# while True:
#     print("------Options------")
#     print("1 = Calculator (addition only)")
#     print("2 = Exit")
#     qn1 = input("Choose Option: ")
#     if qn1 == "1":
#         while True:
#             qn2 = int(input("Enter an integer: "))
#             total += qn2
#             qn3 = input("Would you like the total? (Y or N) ")
#             if qn3 == "Y":
#                 print(f"Total = {total}")
#                 break
            
#     elif qn1 == "2":
#         print("Goodbye!") 
#         break
#     else:
#         print("Please enter a valid option. ")





#------------------------------------------------------------
# Exercise 7: While True  (Skip Negatives)
# Repeatedly accept integers. If number is negative, skip and ignore it.
# Stop on 0. Print count of valid positives and their sum.
# Sample Inputs: -3, 5, 12, -1, 4, 0
# Example Output: Count = 3, Sum = 21
#------------------------------------------------------------





#------------------------------------------------------------
# Exercise 8: Presence Check (Non-Empty String)
# Ask for a name. Keep asking until a non-empty name is entered.
# Then greet the user.
# Sample Input: "" -> "   " -> "Alex"
# Example Output: Hello, Alex!
#------------------------------------------------------------






#------------------------------------------------------------
# Exercise 9: Length Check (Username)
# Ask for a username that must be 5 to 12 characters long.
# Keep prompting until valid, then print "Username accepted".
# Sample Inputs: "ab" (invalid), "student01" (valid)
#------------------------------------------------------------






#------------------------------------------------------------
# Exercise 10: Range Check (Quiz Score)
# Ask for an integer score between 0 and 100 inclusive.
# Keep prompting until valid, then print "Score recorded: ".
# Sample Inputs: 120 (invalid), -5 (invalid), 85 (valid)
#------------------------------------------------------------