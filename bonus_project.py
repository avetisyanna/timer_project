import time

user_input = input("Enter time (seconds or MM:SS): ")

try:
    if ":" in user_input:
        minutes, seconds = user_input.split(":")
        total_seconds = int(minutes) * 60 + int(seconds)
    else:
        total_seconds = int(user_input)

    if total_seconds < 0:
        print("Please enter a positive number!")
    else:
        print(f"Starting timer...")

        while total_seconds >= 0:
            mins = total_seconds // 60
            secs = total_seconds % 60

            print(f"Time left: {mins:02}:{secs:02}", end="\r")

            if total_seconds > 0:
                time.sleep(1)

            total_seconds -= 1

        print("\nTime is up! 🔔")

except ValueError:
    print("Error: Please enter seconds or time as MM:SS!")