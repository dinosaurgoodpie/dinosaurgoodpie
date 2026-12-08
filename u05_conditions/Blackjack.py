### Blackjack game programme
# 1) deal out cards to banker(computer) and player
# 2) check if player has 21
# 4) check if banker has 21
# 5) ask player if he wants to hit
# 6) code most logical decision for banker
# 7) compare banker and player and show winner

import random
pcard1 = random.randint(1, 13)
pcard2 = random.randint(1, 13)
bcard1 = random.randint(1, 13)
bcard2 = random.randint(1, 13)
if pcard1 > 10:
    pcard1 = 10
if pcard2 > 10:
    pcard2 = 10
if bcard1 > 10:
    bcard1 = 10
if bcard2 > 10:
    bcard2 = 10
ptotal = pcard1 + pcard2
btotal = bcard1 + bcard2
print(f"Your cards are {pcard1} and {pcard2}.")
print(btotal)
# if ptotal == 21:
#     print("You win!")
# elif btotal == 21 and ptotal < 21:
#     print("You lose! Banker has 21!")





while True:
    phitqn1 = input("Do you want to hit? ")
    if phitqn1 == "no":
        print("Hello")
        break
    elif phitqn1 == "yes":
        print("Hi")
        phit1 = random.randint(1,13)
        if phit1 > 10:
            phit1 = 10
        ptotal += phit1
        print(f"Your total is now {ptotal}.")
    
    
    