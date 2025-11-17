import random

print("Welcome to the Number Guessing Game!\nI'm thinking of a number between 1 and 100.\nYou have 5 chances to guess the correct number.")
print("  ")
print("Please select the difficulty level:\n1. Easy (10 chances)\n2. Medium (5 chances)\n3. Hard (3 chances)")

guess = 0
level = ""

def main():
    player_difficulty = input()
    if player_difficulty == 1:
        print("You have 10 chances")
        guess = 10
        level = "Easy"
    if player_difficulty == 2:
        print("You have 5 chances")
        guess = 5
        level = "Medium"
    if player_difficulty == 3:
        print("You have 3 chances")
        guess = 3
        level = "Hard"
    else:
        raise ValueError("Choose between 1 and 3 please!")

    print(f"Great! You have selected the {level} difficulty level.\nLet's start the game!")


    computer_choice = random.randint(1, 100)

    player_input = input("Enter your Guess:" )
    
    

    while guess > 0:
        if player_input < computer_choice:
            return f"Incorrect! The number is greater than {player_input}."
        elif player_input > computer_choice:
            return f"Incorrect! The number is less than {player_input}."
        else:
            return f"Congratulations! You guessed the correct number in {guess} attempts."
        guess -= 1

        if guess == 0:
            break

    
   




if __name__ == "__main__":
    main()