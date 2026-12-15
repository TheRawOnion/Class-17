import random
while True:
    user_action = input("Pick your choice (rock, paper or scissors): ")
    possible_actions = ["rock", "paper", "scissors"]
    computer_action = random.choice(possible_actions)
    print("you chose {user_action}, computer chose {computer_action}.\n")
    if user_action == computer_action:
        print("Both users chose {user_action}, its a tie.")
    elif user_action == "rock":
        if computer_action == "scissors":
            print("You win, rock SMASHES scissors!")
        else:
            print("Paper covers rock, you lose.")
    elif user_action == "paper":
        if computer_action == "rock":
            print("You win, paper COVERS rock!")
        else:
            print("Scissors cuts paper, you lose.")
    elif user_action == "scissors":
        if computer_action == "paper":
            print("You win, scissors CUTS paper!")
        else:
            print("Rock smashes scissors, you lose.")
    playagain = input("Play again? (y/n): ")
    if playagain != "y":
        break