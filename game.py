
import random

def play_game():

    choices = ["rock", "paper", "scissors"]

    user_score = 0
    computer_score = 0

    print("================================")
    print("   ROCK PAPER SCISSORS GAME")
    print("================================")

    while True:

        print("\nChoose your option:")
        print("1. Rock")
        print("2. Paper")
        print("3. Scissors")
        print("4. Exit")

        user_choice = input("Enter your choice (1-4): ")

        if user_choice == "4":
            print("\nThanks for playing!")
            break

        if user_choice not in ["1", "2", "3"]:
            print("Invalid choice! Try again.")
            continue

        computer_choice = random.choice(choices)

        user = choices[int(user_choice) - 1]

        print("\nYou chose:", user)
        print("Computer chose:", computer_choice)

        if user == computer_choice:
            print("Result: It's a Tie!")

        elif (
            (user == "rock" and computer_choice == "scissors")
            or (user == "paper" and computer_choice == "rock")
            or (user == "scissors" and computer_choice == "paper")
        ):
            print("Result: You Win!")
            user_score += 1

        else:
            print("Result: Computer Wins!")
            computer_score += 1

        print("\n------ SCORE BOARD ------")
        print("Your Score:", user_score)
        print("Computer Score:", computer_score)

    print("\nFinal Score:")
    print("Your Score:", user_score)
    print("Computer Score:", computer_score)


play_game()
