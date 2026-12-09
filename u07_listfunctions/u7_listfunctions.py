### list # -- square bracket , can store str, int, bool, list, dict ... all variable types
# create a list of planets
# planets = ["Mercury", "Venus","Earth","Mars","Jupiter","Saturn","Neptune","Uranus"] # -- commas separate items
# print(planets)

# retrieve a value from a list
# var1 = planets[5]
# print(var1)

# change a value in the list
# planets[3] = "Musk"
# print(planets) # -- to prove it worked

# delete a value from the list (known position only)
# del planets[4]
# print(planets)

# delete using value remove()  (known value only)
# planets.remove("Saturn")
# print(planets)

# add a value into a list # -- always adds to the end of the list
# planets.append("Pluto")
# print(planets)

### loop through all the values in a list
# for p in planets:
#     print(p)

## check if a value exists in a list
# check = "Earth"
# if check in planets:
#     print(f"{check} is a planet.")
# else:
    #  print(f"{check} is not a planet.")

# concept that a string is a list of char
# country = "SINGAPORE" # a string is a list of characters
# print(country[3])



#practice_for.py exercise 8:

# country = "SINGAPORE"
# for i in range(len(country)): # -- len is length of string
#     print(f"{i}:{country[i]}")

    




#------------------------------------------------------------
# Exercise 13: Loop through a List (index + value)
# Print each item with a 1-based index like "1) apple", "2) banana", ...
# Data:
# fruits = ["apple", "banana", "cherry", "durian"]
# for i in range(1, len(fruits)+1):
#     print(f"{i}) {fruits[i-1]}")




# test = [ 4, 5, 6, "Hello", "Hi", "6"]
# print(f"{test[0] + test[5]} = 10.")