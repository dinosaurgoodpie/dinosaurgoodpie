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
# show itemised receipt with total
menu = {"spaghetti":15.95, "hamburger":7.90, "coke":2.50, "mushroom Soup":5.70, "fries":6.00, "waffles": 9.00}
order = {}
total = 0
while True:
    choice = input("What would you like to eat today? ").lower()
    # print(choice)
    if choice in menu:
        # print("lalalaa")
        choice2 = input(f"{choice} will cost ${menu[choice]}. Do you want it? ").lower()
        if choice2 == "yes":
            print(f"You have ordered {choice}.")
            order[choice] = menu[choice]
            choice3 = input("Is that all? ").lower()
            if choice3 == "yes":
                print("Thank you! Your order is:")
                for choice in order:
                    print(f"{choice}: ${menu[choice]}")
                    total += menu[choice]
                print(f"Your total will be ${total}.")
                break
    else:
        print(f"Our apologies, we do not sell {choice}.")



# # Your order is:
# Spaghetti: $15.95
# Spaghetti: $15.95
# Spaghetti: $15.95
# Spaghetti: $15.95

# Total: $XX.XX
