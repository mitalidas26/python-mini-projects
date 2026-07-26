"""
KBC (Kaun Banega Crorepati) - Console Quiz Game
------------------------------------------------
- 10 questions, prize money doubles-ish each level.
- Two lifelines: 50-50 and Skip.
- Wrong answer ends the game (like the real show), showing money won.
"""

import random

QUESTIONS = [
    {"q": "What is the capital of India?", "options": ["Mumbai", "Delhi", "Chennai", "Kolkata"], "answer": "Delhi", "prize": 1000},
    {"q": "Who wrote the Indian National Anthem?", "options": ["Bankim Chandra", "Rabindranath Tagore", "Sarojini Naidu", "Iqbal"], "answer": "Rabindranath Tagore", "prize": 2000},
    {"q": "Which planet is known as the Red Planet?", "options": ["Venus", "Jupiter", "Mars", "Saturn"], "answer": "Mars", "prize": 5000},
    {"q": "What is the currency of Japan?", "options": ["Won", "Yuan", "Yen", "Ringgit"], "answer": "Yen", "prize": 10000},
    {"q": "Who is known as the Father of Computers?", "options": ["Alan Turing", "Charles Babbage", "Bill Gates", "Tim Berners-Lee"], "answer": "Charles Babbage", "prize": 20000},
    {"q": "Which is the longest river in the world?", "options": ["Amazon", "Nile", "Ganga", "Yangtze"], "answer": "Nile", "prize": 40000},
    {"q": "In which year did India gain independence?", "options": ["1945", "1946", "1947", "1948"], "answer": "1947", "prize": 80000},
    {"q": "Which gas do plants absorb from the atmosphere?", "options": ["Oxygen", "Nitrogen", "Carbon Dioxide", "Hydrogen"], "answer": "Carbon Dioxide", "prize": 160000},
    {"q": "Who painted the Mona Lisa?", "options": ["Van Gogh", "Picasso", "Da Vinci", "Michelangelo"], "answer": "Da Vinci", "prize": 320000},
    {"q": "What is the smallest prime number?", "options": ["0", "1", "2", "3"], "answer": "2", "prize": 700000},
]

def play():
    print("=" * 50)
    print("Welcome to Kaun Banega Crorepati (Console Edition)")
    print("=" * 50)

    lifelines = {"50-50": True, "skip": True}
    money_won = 0

    for i, item in enumerate(QUESTIONS, start=1):
        print(f"\nQuestion {i} for ₹{item['prize']}:")
        print(item["q"])
        options = item["options"][:]

        while True:
            for idx, opt in enumerate(options, start=1):
                print(f"  {idx}. {opt}")

            print("\nOptions: [1-{}]  |  lifeline:5050  |  lifeline:skip  |  quit".format(len(options)))
            choice = input("Your answer: ").strip().lower()

            if choice == "quit":
                print(f"\nYou walked away with ₹{money_won}. Thanks for playing!")
                return

            if choice == "lifeline:5050":
                if lifelines["50-50"]:
                    wrong_options = [o for o in options if o != item["answer"]]
                    remove = random.sample(wrong_options, k=len(options) - 2)
                    options = [o for o in options if o not in remove]
                    lifelines["50-50"] = False
                    print("50-50 used! Two wrong options removed.")
                    continue
                else:
                    print("You've already used the 50-50 lifeline.")
                    continue

            if choice == "lifeline:skip":
                if lifelines["skip"]:
                    lifelines["skip"] = False
                    print("Question skipped!")
                    break
                else:
                    print("You've already used the Skip lifeline.")
                    continue

            if choice.isdigit() and 1 <= int(choice) <= len(options):
                selected = options[int(choice) - 1]
                if selected == item["answer"]:
                    money_won = item["prize"]
                    print(f"Correct! You've won ₹{money_won} so far.")
                    break
                else:
                    print(f"\n❌ Wrong answer! The correct answer was '{item['answer']}'.")
                    print(f"Game over. You leave with ₹{money_won}.")
                    return
            else:
                print("Invalid input, try again.")

    print(f"\n🏆 Congratulations! You've won the full prize: ₹{money_won}!")

if __name__ == "__main__":
    play()