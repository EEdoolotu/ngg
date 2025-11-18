import random
import time

def get_valid_input(prompt, valid_range=None):
    """prompt until a valid value is used"""
    while True:
        user_input = input(prompt).strip()

        try:
            value = int(user_input)

            if valid_range and value not in valid_range:
                print("Please enter a valid number")
                continue

            return value

        except ValueError:
            print("Invalid input. Please enter a number")

def play_game(high_scores, history):
    
    print("Please select the difficulty level:\n1. Easy (10 chances)\n2. Medium (5 chances)\n3. Hard (3 chances)")

    #Time to select the difficulty 

    difficulty = get_valid_input("Choose a number to select the difficulty you prefer: ", valid_range=[1, 2, 3])

    if difficulty == 1:
        attempts_left = 10
        level = "Easy"
    elif difficulty == 2:
        attempts_left = 5
        level = "Medium"
    else:
        attempts_left = 3
        level = "Hard"

    print(f"Great! You have selected the {level} difficulty level. You have {attempts_left} attempts left. Let's start the game.")
    
    start_time = time.time() 
    computer_choice = random.randint(1, 100)
    attempts_used = 0
    won = False

    while attempts_left > 0:
        guess = get_valid_input(f"Enter your guess(Attempts left: {attempts_left}): ", range(1, 101))
        attempts_used += 1

        if guess < computer_choice:
            print(f"Incorrect! The number is greater than {guess}")
            attempts_left -= 1
        elif guess > computer_choice:
            print(f"Incorrect! The number is less than {guess}")
            attempts_left -= 1
        else:
            print(f"Congratulations! You guessed the correct number {computer_choice} in {attempts_used} attempts.")
            won = True

            if level not in high_scores or attempts_used < high_scores[level]:
                high_scores[level] = attempts_used
            break
    end_time = time.time()
    duration = round(end_time - start_time, 2)
    if not won:
        print(f"😢 Out of attempts! The number was {computer_choice}.")
    
    print(f"Round completed in {duration} seconds.")

    history.append({
        "difficulty": level,
        "attempts_used": attempts_used,
        "won": won,
        "time": duration

    })

def show_summary(high_scores, history):
    print("========GAME SUMMARY======")
    print(f"\nHigh Scores (least attempts per difficulty):")

    if high_scores:
        for level, score in high_scores.items():
            print(f"{level}: {score} attempts")
    else:
        print("No high scores yet.")

    print("\nPrevious Rounds: ")
    if history:
        for i, round_data in enumerate(history, 1):
            status = "Won" if round_data["won"] else "Lost"
            print(f"Round {i}: {round_data['difficulty']} - {status} in {round_data["attempts_used"]} attempts in {round_data["time"]} seconds.")

    else:
        print("No rounds played yet.")
    print("===========================\n")


def main():
    high_scores = {}
    history = []

    print("Welcome to the Number Guessing Game CLI!\nI'm thinking of a number between 1 and 100.\nYou have multiple chances to guess the correct number.")
    while True:
        play_game(high_scores, history)
        show_summary(high_scores, history)

        play_again = input("Do you want to play another round? (y/n): ").strip().lower()
        if play_again not in ["y", "yes"]:
            print("\nThanks for playing! Goodbye!\n")
            break






if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nGame cancelled. Thanks for playing!")
        
