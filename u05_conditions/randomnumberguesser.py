### Random number guesser programme (guess a random number between 1 - 100, 7 chances)
# Think about what things I learnt I can use
# 1) generate a random number
# 2) if/else conditions to check
# 3) input() to ask player to guess
# 4) for_loop to repeat 7 times


import random
rannum = random.randint(1, 100)
print(rannum)
numguess = 0
for i in range(7):
    while True: # -- input validation (100% tested in G3 Computing)
        guess = input("What is your guess? ") # -- put inside while_True as their guess is what you are checking
        if not guess.isdigit():
            print("You must enter a number.")
        elif int(guess) < 1 or int(guess) > 100: # -- can use conversion since after the .isdigit, it must be a digit for this to run
            print("Guess must be between 1 to 100.")
        else: 
            print("Guess accepted.")
            guess = int(guess) # -- so guess becomes integer again
            break
    if guess == rannum:
        print("Correct!!!")
        break ## -- stop the loop, unnatural end to the loop
    elif guess > rannum:
        print("My number is smaller...")
    elif guess < rannum:
        print("My number is bigger...")
    if numguess == 6:                                                   # |
        print(f"You have run out of guesses... The answer is {rannum}") # | 
    numguess += 1                                                       # | more inefficient way to tell player they have run out of guesses
else: # -- runs when the loop ends naturally (no break)               | 
    print(f"You have run out of guesses... The answer is {rannum}") # | better way to tell player they have run out of guesses