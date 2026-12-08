list1 = [2944, 5490, 2357, 2619, 1177, 451, 8299, 2533, 4682, 6040,
         5972, 7532, 4382, 8311, 6664, 4918, 3656, 3769, 6179, 7720,
         1777, 7149, 2175, 8665, 4586, 5208, 320, 1314, 8950, 4884,
         756, 6196, 5935, 5291, 8619, 2630, 1831, 3127, 4698, 6291,
         2478, 5792, 9362, 7348, 8040, 3556, 598, 6187, 8959, 880,
         6601, 538, 3439, 8508, 8649, 5139, 8076, 78, 6776, 362,
         6368, 6460, 8604, 1763, 1713, 2354, 2167, 6612, 8149, 7961,
         4270, 5285, 7346, 5667, 2102, 900, 8063, 4577, 2285, 9592,
         5671, 537, 9777, 9421, 5455, 1241, 990, 3745, 8443, 4213,
         4183, 2463, 9562, 8137, 5101, 397, 6966, 9927, 7473, 4105]

# find the sum
# total = 0 # -- sum() is smth
# for num in list1:
#     total += num
# print(total)


# print(sum(list1)) # -- if qn nvr say how to calculate total, js use this. if not use manual way [ faster ]


# # find the count

# print(len(list1)) # -- len() is length(function) # -- faster


# count = 0
# for num in list1:
#     count += 1

# # find the average

# average = total / count
# print(average)

# # find the biggest and smallest number in the list
# biggest = max(list1) # -- max() is a function [ faster ]
# smallest = min(list1) # -- min() is a function [ faster ]

# ### find biggest without max()

# big = list1[0] # -- assume the first number is biggest
# for num in list1:
#     if num > big:
#         big = num
# print(big)

# ### find smallest without min()

# small = list1[0]
# for num2 in list1:
#     if small > num2:
#         small = num2
# print(small)




######################################################
# Question 2:
# The school's swimming coach has recorded the 50m freestyle 
# swim times (in seconds) for 15 swimmers. 
# Using the list provided, find and display the fastest and slowest swim times, 
# along with their swim lane position in the list.

# Assume that the first item in the list is swim lane position 1.
#####################################################
swim_times = [32.5, 30.1, 33.8, 29.6, 31.2, 34.0, 28.9, 
              30.4, 32.1, 27.5, 35.6, 31.8, 29.2, 33.0, 30.5]
# Answer for Question 2 here
fastest = swim_times[0]
slowest = swim_times[0]
fastest_lane = 0
slowest_lane = 0
for i in range(len(swim_times)):
    if swim_times[i] > fastest:
        fastest = swim_times[i]
        fastest_lane = i
    if swim_times[i] < slowest:
        slowest = swim_times[i]
        slowest_lane = i

print(f"The fastest time is {fastest} from lane {fastest_lane+1}.")
print(f"The slowest time is {slowest} from lane {slowest_lane+1}.")






