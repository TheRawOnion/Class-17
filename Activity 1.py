import random
playing = True
number = str(random.randint(0, 9))
print("We are going to play a game where you guess my number from 0 - 9.")
print("If you get the answer right, the game ends.")
while playing:
    guess = input("Give me your best guess! \n")
    if number == guess:
        print("You win the game!")
        print("The number was,", number)
        break
    else:
        print("That isn't quite right, try again!\n")
