import random

options = ["rock", "paper", "scissors"]

def decide_winner(user, computer):
    if user == computer:
        return "tie"
    if (user == "rock" and computer == "scissors") or \
       (user == "paper" and computer == "rock") or \
       (user == "scissors" and computer == "paper") or \
        (user == "bomb" and computer == "rock"):
        return "user"
    return "computer"

def main():
    user = input("Choose rock, paper, or scissors: ").strip().lower()
    if user not in options:
        print("Invalid choice. Please type rock, paper, or scissors.")
        return  # ends this run; later we'll loop
    computer = random.choice(options)
    print(f"You chose: {user}")
    print(f"Computer chose: {computer}")

    result = decide_winner(user, computer)
    if result == "tie":
        print("It's a tie!")
    elif result == "user":
        print("You win!")
    else:
        print("You lose!")

if __name__ == "__main__":
    main()