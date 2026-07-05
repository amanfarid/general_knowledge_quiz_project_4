from questions import questions
from utils import clear_screen


def start_quiz():

    score = 0

    clear_screen()

    print("========== GENERAL KNOWLEDGE QUIZ ==========\n")

    for number, question in enumerate(questions, start=1):

        print(f"Question {number}")
        print(question["question"])

        for option in question["options"]:
            print(option)

        answer = input("\nEnter your answer (A/B/C/D): ").upper()

        while answer not in ["A", "B", "C", "D"]:
            answer = input("Invalid input. Enter A, B, C or D: ").upper()

        if answer == question["answer"]:
            print("Correct!\n")
            score += 1
        else:
            print(f"Wrong! Correct Answer: {question['answer']}\n")

    clear_screen()

    print("========== QUIZ RESULT ==========\n")

    print(f"Total Questions : {len(questions)}")
    print(f"Correct Answers : {score}")
    print(f"Wrong Answers   : {len(questions) - score}")
    print(f"Score           : {score}/{len(questions)}")

    percentage = (score / len(questions)) * 100

    print(f"Percentage      : {percentage:.2f}%")

    if percentage >= 80:
        print("\nExcellent Performance!")

    elif percentage >= 60:
        print("\nGood Job!")

    else:
        print("\nKeep Practicing!")