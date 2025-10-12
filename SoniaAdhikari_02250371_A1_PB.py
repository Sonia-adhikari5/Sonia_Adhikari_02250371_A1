import random

def guess_number_game():
    """
    Guess Number Game:
    The computer chooses a number between 1 and 100 (inclusive).
    The player repeatedly guesses until they find the number.
    Each guess receives feedback ("Too low", "Too high").
    The game counts the number of attempts and shows it when the player wins.
    Input validation ensures guesses are integers in range.
    """
    print("\n--- Guess Number Game ---")
    secret = random.randint(1, 100)
    attempts = 0

    while True:
        user_input = input("Guess a number between 1 and 100 (or type 'q' to quit): ").strip()
        if user_input.lower() == 'q':
            print("You quit the game. The number was:", secret)
            return

        # Validate integer input
        try:
            guess = int(user_input)
        except ValueError:
            print("Invalid input: please type an integer between 1 and 100.")
            continue

        if guess < 1 or guess > 100:
            print("Please choose a number within 1 to 100.")
            continue

        attempts += 1
        if guess < secret:
            print("Too low! Try again.")
        elif guess > secret:
            print("Too high! Try again.")
        else:
            print(f"Correct! The number was {secret}.")
            print(f"You guessed it in {attempts} attempts.")
            return


def rock_paper_scissors():
    """
    Rock Paper Scissors Game:paper
    The player plays rounds against the computer.
    Valid moves: rock, paper, scissors.
    Keeps a running tally of wins, losses, and draws.
    Player may exit the game by entering 'q'.
    """
    print("\n--- Rock Paper Scissors ---")
    choices = ("rock", "paper", "scissors")
    wins = losses = draws = 0

    while True:
        player = input("Enter 'rock', 'paper', or 'scissors' (or 'q' to quit): ").strip().lower()
        if player == 'q':
            print("\nFinal score:")
            print(f"Wins: {wins}  Losses: {losses}  Draws: {draws}\n")
            return
        if player not in choices:
            print("Invalid choice. Please type rock, paper, or scissors.")
            continue

        computer = random.choice(choices)
        print("Computer chose:", computer)

        if player == computer:
            print("It's a draw.")
            draws += 1
        elif (player == "rock" and computer == "scissors") or \
             (player == "scissors" and computer == "paper") or \
             (player == "paper" and computer == "rock"):
            print("You win this round!")
            wins += 1
        else:
            print("You lose this round.")
            losses += 1
        # show running score after each round
        print(f"Score -> Wins: {wins}, Losses: {losses}, Draws: {draws}\n")


def main_menu():
    """
    Main menu that allows the user to choose a game or exit.
    """
    while True:
        print("=== CSF Assignment 1 - Part B ===")
        print("1. Play Guess Number Game")
        print("2. Play Rock Paper Scissors")
        print("3. Exit")
        choice = input("Enter your choice (1-3): ").strip()

        if choice == '1':
            guess_number_game()
        elif choice == '2':
            rock_paper_scissors()
        elif choice == '3':
            print("Goodbye! Exiting the games program.")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.\n")


if __name__ == "__main__":
    main_menu()
