import random

user_score = 0
computer_score = 0

choices = ["rock", "paper", "scissors"]

print("Welcome to Rock, Paper, Scisors Game!")
print("Rules:")
print("Rock beats Scisors")
print("Scisors beats Paper")
print("Paper beats Rock\n")

while True:
    user_choice = input("Enter rock, paper, or scisors: ").lower()

    if user_choice not in choices:
        print("Invalid choice! Please try again.\n")
        continue

    computer_choice = random.choice(choices)

    print(f"\nYou chose: {user_choice}")
    print(f"Computer chose: {computer_choice}")

    if user_choice == computer_choice:
        print("Result: It's a Tie!")

    elif (
        (user_choice == "rock" and computer_choice == "scisors") or
        (user_choice == "scisors" and computer_choice == "paper") or
        (user_choice == "paper" and computer_choice == "rock")
    ):
        print("Result: You Win!")
        user_score += 1

    else:
        print("Result: You Lose!")
        computer_score += 1

    print(f"Score → You: {user_score} | Computer: {computer_score}")

    play_again = input("\nDo you want to play again? (yes/no): ").lower()
    if play_again != "yes":
        print("\nThanks for playing!")
        break
