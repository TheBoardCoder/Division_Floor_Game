# Note: The easiest way to do this is to multiply the equation by
# 2 when you have a decimal. If running count is positive then
# divide by the number that would give you a positive remainder.
# If running count is negative go to the higher negative number

import random
import math
import time

print("--- Isolated True Count Division Practice ---")
print("Type 'e' to exit, 'p' to pause, and 'r' to restart.\n")
print("Always floor your answer!\n")

# Cumulative trackers (lasts the entire script run)
cum_total = 0
cum_correct = 0

# Session trackers (resets automatically every 5 questions)
sess_total = 0
sess_correct = 0

# Timer variables
session_start = time.time()
paused = False
pause_start = 0

while True:

    # Pause loop
    while paused:
        command = input("⏸️ Timer paused. Type 'r' to restart or 'e' to exit: ").lower()

        if command == "r":
            # Adjust session start so paused time isn't counted
            session_start += time.time() - pause_start
            paused = False
            print("▶️ Timer restarted.\n")
        elif command == "e":
            print("Goodbye!")
            exit()
        else:
            print("Please enter 'r' or 'e'.")

    rc = random.randint(-24, 56)
    half_decks_left = random.randint(1, 16)
    decks_left = half_decks_left / 2
    correct_tc = math.floor(rc / decks_left)

    user_ans = input(
        f"Running Count: {rc} | Decks Left: {decks_left} -> What is the Floored TC? "
    ).lower()

    if user_ans == "e":
        break

    if user_ans == "p":
        paused = True
        pause_start = time.time()
        continue

    try:
        user_int = int(user_ans)

        # Increment both trackers
        cum_total += 1
        sess_total += 1

        if user_int == correct_tc:
            print("✅ Correct!")
            cum_correct += 1
            sess_correct += 1
        else:
            print(
                f"❌ Wrong. {rc} ÷ {decks_left} is {rc / decks_left:.2f}. Floored down it is: {correct_tc}"
            )

        # Every 5 questions
        if sess_total == 5:
            cum_acc = (cum_correct / cum_total) * 100
            sess_acc = (sess_correct / sess_total) * 100

            # Total session time
            session_time = time.time() - session_start

            # Format the time
            if session_time < 60:
                time_display = f"{session_time:.1f} seconds"
            else:
                minutes = int(session_time // 60)
                seconds = session_time % 60

                if minutes == 1:
                    time_display = f"1 minute {seconds:.1f} seconds"
                else:
                    time_display = f"{minutes} minutes {seconds:.1f} seconds"

            print(f"\n📊 Milestone: You have answered {cum_total} questions.")
            print(f"⏱️ 5-Question Session Time: {time_display}")
            print(f"🎯 Recent 5-Question Session Accuracy: {sess_acc:.1f}%")
            print(f"📈 Cumulative Accuracy: {cum_acc:.1f}%")

            # Pause until the user is ready to continue
            input("\nPress Enter to load the next 5-question session...")

            print("\n🔄 Session reset! Starting a fresh 5-question block...")
            print("Type 'e' to exit, 'p' to pause, and 'r' to restart")

            input("\nPress Enter to begin...")

            # Reset session counters
            sess_total = 0
            sess_correct = 0

            # Reset timer
            session_start = time.time()

        else:
            print()

    except ValueError:
        print("Please enter an integer, 'p', or 'e' to exit.\n")