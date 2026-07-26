"""
Snake, Water, Gun
-----------------
Rules:
- Snake drinks Water     -> Snake beats Water
- Water drowns Gun       -> Water beats Gun
- Gun kills Snake        -> Gun beats Snake
Play against the computer for a set number of rounds.
"""

import random

CHOICES = ["snake", "water", "gun"]

BEATS = {
    "snake": "water",
    "water": "gun",
    "gun": "snake",
}

def get_computer_choice():
    return random.choice(CHOICES)

def decide_winner(user, computer):
    if user == computer:
        return "tie"
    elif BEATS[user] == computer:
        return "user"
    else:
        return "computer"

def play():
    print("=== Snake, Water, Gun ===")
    print("Snake beats Water | Water beats Gun | Gun beats Snake\n")

    try:
        rounds = int(input("How many rounds do you want to play? "))
    except ValueError:
        rounds = 3
        print("Invalid input, defaulting to 3 rounds.")

    user_score = 0
    computer_score = 0

    for round_num in range(1, rounds + 1):
        print(f"\n--- Round {round_num} ---")
        user_choice = input("Choose snake / water / gun: ").strip().lower()

        if user_choice not in CHOICES:
            print("Invalid choice, skipping this round.")
            continue

        computer_choice = get_computer_choice()
        print(f"Computer chose: {computer_choice}")

        result = decide_winner(user_choice, computer_choice)
        if result == "tie":
            print("It's a tie!")
        elif result == "user":
            print("You win this round!")
            user_score += 1
        else:
            print("Computer wins this round!")
            computer_score += 1

    print("\n=== Final Score ===")
    print(f"You: {user_score}  |  Computer: {computer_score}")
    if user_score > computer_score:
        print("🏆 You won the game!")
    elif user_score < computer_score:
        print("💻 Computer won the game!")
    else:
        print("🤝 It's an overall tie!")

if __name__ == "__main__":
    play()