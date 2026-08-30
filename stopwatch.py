# Chérine El Shahat
# Stopwatch

import time

while True:
    print()
    print("Stopwatch")
    print("---------")
    print("1. Start")
    print("2. Quit")

    choice = input("Choose an option: ")

    if choice == "1":
        input("Press ENTER to start.")

        start_time = time.time()

        print("Stopwatch started.")
        input("Press ENTER to stop.")

        end_time = time.time()
        elapsed_time = end_time - start_time

        minutes = int(elapsed_time // 60)
        seconds = elapsed_time % 60

        print()
        print("Time:")
        print(minutes, "minute(s)", round(seconds, 2), "second(s)")

        again = input("Run again? (yes/no): ")

        if again != "yes":
            print("Stopwatch closed.")
            break

    elif choice == "2":
        print("Stopwatch closed.")
        break

    else:
        print("Invalid choice.")