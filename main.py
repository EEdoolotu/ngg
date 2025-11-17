import random

print("Welcome to the Number Guessing Game!\nI'm thinking of a number between 1 and 100.\nYou have 5 chances to guess the correct number.")
print("  ")
print("Please select the difficulty level:\n1. Easy (10 chances)\n2. Medium (5 chances)\n3. Hard (3 chances)")



def main():
    guess = 0
    level = ""
    player_difficulty = int(input())
    if player_difficulty == 1:
        print("You have 10 chances")
        guess = 10
        level = "Easy"
    elif player_difficulty == 2:
        print("You have 5 chances")
        guess = 5
        level = "Medium"
    elif player_difficulty == 3:
        print("You have 3 chances")
        guess = 3
        level = "Hard"
    elif type(player_difficulty) == str:
        raise ValueError("Only input numbers please")
    else:
        raise ValueError("Choose between 1 and 3 please!")

    print(f"Great! You have selected the {level} difficulty level.\nLet's start the game!")

    computer_choice = random.randint(1, 100)
    
    attempts_left = guess
    attempts_used = 0
    while attempts_left > 0:
        player_input = int(input("Enter your Guess:" ))
        attempts_left -= 1
        attempts_used += 1
        if player_input < computer_choice:
            print(f"Incorrect! The number is greater than {player_input}.")
        elif player_input > computer_choice:
            print(f"Incorrect! The number is less than {player_input}.")
        elif player_input == computer_choice:
            print(f"Congratulations! You guessed the correct number in {attempts_used} attempts.")
            break

    else:
        print(f"You have used all your {attempts_used} attempts")
        

    return 


    
   




if __name__ == "__main__":
    main()