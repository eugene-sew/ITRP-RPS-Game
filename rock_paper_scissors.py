import random


print("*" * 60)
print("WELCOME TO ROCK, PAPER, SCISSORS")
print("*" * 60)


player_name = input("What is your name? \n" ).strip()

print(f"Hello {player_name}, Welcome Come to the Platform")

player_score,computer_score = 0,0
tie_score = 0
game_choices = ["rock", "paper", "scissors"]


while True: 
    
    print(" Choices: rock, paper, scissors")
    computer_choice = random.choice(game_choices)

    player_choice = input("\n Select an option from the choices above \n >>> ").strip().lower()

    if player_choice == "quit" or player_choice == "q":
        break

    if player_choice not in game_choices:
        print("Invalid choice, Try again")
        player_choice = input("\n Select an option from the choices above \n >>> ").strip().lower()

    if player_choice == computer_choice:
        print("Oww, that's a tie")
        print(f"You both chose {player_choice} and {computer_choice}")
        tie_score += 1

    elif ( 
        (player_choice == "rock" and computer_choice == "scissors") or 
        (player_choice == "paper" and computer_choice == "rock") or 
        (player_choice == "scissors" and computer_choice == "paper")
    ):
        print(f"You've won the game , {player_name}")
        print(f"You chose {player_choice} and the computer chose {computer_choice}")

        player_score += 1
    else:
        print("Computer wins")
        print(f"You chose {player_choice} and the computer chose {computer_choice}")

        computer_score += 1



