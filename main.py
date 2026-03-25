from game_logic import determine_winner
from ai_model import SmartAI


def play_game():
    user_score = 0
    computer_score = 0

    ai = SmartAI()

    # Best-of-N mode
    try:
        target_score = int(input("Play till how many wins? (e.g., 3 or 5): "))
    except ValueError:
        print("Invalid input. Defaulting to 3 wins.")
        target_score = 3

    while True:
        user_move = input("\nEnter rock, paper, or scissors (or 'quit' to exit): ").lower()

        if user_move == "quit":
            print("\nFinal Score:")
            print(f"You: {user_score} | Computer: {computer_score}")
            print("Thanks for playing!")
            break

        if user_move not in ["rock", "paper", "scissors"]:
            print("Invalid move! Try again.")
            continue

        # AI prediction (for display)
        predicted = ai.predict_user_move()
        if predicted:
            print(f"(AI predicts you might play: {predicted})")

        computer_move = ai.get_ai_move()

        # Clean UI output
        print("\n-----------------------------")
        print(f"You chose     : {user_move}")
        print(f"Computer chose: {computer_move}")
        print("-----------------------------")

        winner = determine_winner(user_move, computer_move)

        # Result display
        if winner == "draw":
            print("Result: It's a DRAW")
        elif winner == "user":
            print("Result: You WIN")
            user_score += 1
        else:
            print("Result: Computer WINS")
            computer_score += 1

        # Update AI with user move
        ai.update_history(user_move)

        # Score display
        print(f"\nScore => You: {user_score} | Computer: {computer_score}")
        print("-----------------------------")

        # Check win condition
        if user_score == target_score:
            print("\n🎉 You won the game!")
            break
        elif computer_score == target_score:
            print("\n💻 Computer won the game!")
            break


if __name__ == "__main__":
    play_game()