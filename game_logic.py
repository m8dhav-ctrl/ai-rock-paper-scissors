import random

# Available moves
MOVES = ["rock", "paper", "scissors"]

def get_computer_move():
    return random.choice(MOVES)

def determine_winner(user_move, computer_move):
    if user_move == computer_move:
        return "draw"
    
    if (
        (user_move == "rock" and computer_move == "scissors") or
        (user_move == "paper" and computer_move == "rock") or
        (user_move == "scissors" and computer_move == "paper")
    ):
        return "user"
    
    return "computer"