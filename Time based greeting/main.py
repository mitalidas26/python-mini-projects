"""
Time Greeting
-------------
Greets the user based on the current time of day, and optionally
by their name. Simple use of the datetime module.
"""

from datetime import datetime

def get_greeting():
    hour = datetime.now().hour

    if 5 <= hour < 12:
        return "Good Morning"
    elif 12 <= hour < 17:
        return "Good Afternoon"
    elif 17 <= hour < 21:
        return "Good Evening"
    else:
        return "Good Night"

def main():
    name = input("What's your name? ").strip()
    greeting = get_greeting()
    current_time = datetime.now().strftime("%I:%M %p")

    if name:
        print(f"{greeting}, {name}! The current time is {current_time}.")
    else:
        print(f"{greeting}! The current time is {current_time}.")

if __name__ == "__main__":
    main()