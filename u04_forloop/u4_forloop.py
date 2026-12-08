# write a loop

# 2 types of loop: for loop & while loop



### to count numbers...
# for i in range(10):
#     print(i)



# i want to have numbers 10 to 20
# range (start, stop)
# for i in range (10, 21):    # -- up to but not including 21
#     print(i)



# # i want only even numbers
# for i in range(2, 25, 2): # -- increment by 2 (therefore only even number)
#     print(i)



# i want to COUNT DOWN from 10 to 1
# for i in range(10, 0, -1):# -- can also be decrement
#     print(i)  


### all type of ranges
# range (stop) -- start from 0, stop at stop
# range (start, stop) -- start from start, stop at stop
# range (start, stop, step) -- start at start, increment/decrement by step, stop at stop




# write a simple program to display times table
# ask user to enter a number (e.g 7)
# output the times table for that number
#e.g.
# 7 x 1 = 7
# 7 x 2 = 7
# 7 x 3 = 21
# ...
# num = int(input("Type the number you want: "))
# for i in range(1, 13):
#     print(f"{num} x {i} = {num * i}")




### for loop to loop through STRING
# name = "Zhining"
# for char in name: # -- use char for characters/letter, i for integers
#     print(f"Give me a {char}!")
# print("Who is the best?!")
# print(f"{name}!!!")



### indentation

# for i in range(3):
#     print("DOG")

#     for j in range(3):  # -- use j just not to mix up with i, but i is still fine ### -- to push inside or outside main for_loop press [CTRL + Left/Right Curly Brace]
#         print("CAT")
