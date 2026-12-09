### functions --- group codes together into 1 block
# define doesnt run anything , it only runs when you call a function

# def hello():    # -- function with no parameters
#     print("How are you? ")  # -- doesnt run/execute


# # call the function
# hello()  # -- first time function is running, eg when the code is running it runs: 8, 3, 4, 9, 10..... continue down


# # say hello to someone with a name
# def greeting(yourname, myname): # --- function with parameter(variable)
#     print(f"Hello, {yourname}.")
#     hello()
#     print(f"My name is {myname}.")

# greeting("David", "Zhi Ning")
# # greeting("Rafael")
# # greeting("Jovan")


# #####################################################
# def area_square(length):
#     area = length ** 2
#     return area

# # find the total area of 5 squares, 5, 7, 9, 11, 13 (length)

# a1 = area_square(5)
# a2 = area_square(7)
# a3 = area_square(9)
# a4 = area_square(11)
# # a5 = area_square(13)
# print(a1+a2+a3+a4+a5)








# find the total area of the squares of this number
nums = [23,54,36,756,623,43,75,659,645,47,87]

def area_square(length):
    area = length ** 2
    return area
total = 0

for i in nums:
    total = total + area_square(i)

print(total)











