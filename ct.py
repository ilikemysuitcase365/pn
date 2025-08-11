import random


choices = ["rock", "paper", "scissors"]


player_choice = input("Enter your choice (rock, paper, scissors): ").lower()
while player_choice not in choices:
        player_choice = input("Invalid choice. Please enter rock, paper, or scissors: ").lower()


computer_choice = random.choice(choices)


if player_choice == computer_choice:
        print("It's a tie!")
elif (player_choice == "rock" and computer_choice == "scissors") or \
         (player_choice == "paper" and computer_choice == "rock") or \
         (player_choice == "scissors" and computer_choice == "paper"):
        print("You win!")
else:
        print("You lose!")