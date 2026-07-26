"""
Medicine Reminder
-----------------
A simple console-based medicine reminder.
- User adds medicines with a name and time (HH:MM, 24-hr format).
- The script checks every few seconds and alerts when it's time to take a dose.
- Uses only the standard library, so it runs anywhere with Python 3.
"""

import time
from datetime import datetime

def add_medicines():
    medicines = []
    print("=== Add your medicines ===")
    while True:
        name = input("Medicine name (or press Enter to stop adding): ").strip()
        if name == "":
            break
        time_str = input(f"What time should '{name}' be taken? (HH:MM, 24-hr): ").strip()
        try:
            datetime.strptime(time_str, "%H:%M")  # validate format
        except ValueError:
            print("Invalid time format, please use HH:MM (e.g. 09:30). Try again.")
            continue
        medicines.append({"name": name, "time": time_str, "taken_today": False})
    return medicines

def reminder_loop(medicines, check_interval=20):
    print("\nReminder started. Press Ctrl+C to stop.\n")
    try:
        while True:
            now = datetime.now().strftime("%H:%M")
            for med in medicines:
                if med["time"] == now and not med["taken_today"]:
                    print(f"\n🔔 REMINDER: It's time to take '{med['name']}'!\n")
                    med["taken_today"] = True  # avoid repeated alerts in the same minute
                elif med["time"] != now:
                    med["taken_today"] = False  # reset once the minute passes
            time.sleep(check_interval)
    except KeyboardInterrupt:
        print("\nReminder stopped. Stay healthy!")

if __name__ == "__main__":
    meds = add_medicines()
    if not meds:
        print("No medicines added. Exiting.")
    else:
        reminder_loop(meds)