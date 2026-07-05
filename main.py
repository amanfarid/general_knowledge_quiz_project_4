from utils import clear_screen, pause, line
from quiz_manager import start_quiz


while True:

    clear_screen()

    line()
    print("      GENERAL KNOWLEDGE QUIZ")
    line()

    print("1. Start Quiz")
    print("2. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        start_quiz()
        pause()

    elif choice == "2":
        clear_screen()
        print("Thank you for playing.")
        break

    else:
        print("\nInvalid choice.")
        pause()