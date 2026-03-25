import random
from collections import defaultdict, Counter

COUNTER_MOVE = {
    "rock": "paper",
    "paper": "scissors",
    "scissors": "rock"
}

class SmartAI:
    def __init__(self):
        self.user_history = []
        self.transition_counts = defaultdict(list)

    def update_history(self, user_move):
        if self.user_history:
            last_move = self.user_history[-1]
            self.transition_counts[last_move].append(user_move)
        
        self.user_history.append(user_move)

    def predict_user_move(self):
        if not self.user_history:
            return None
        
        last_move = self.user_history[-1]

        if last_move in self.transition_counts:
            next_moves = self.transition_counts[last_move]
            if next_moves:
                most_common = Counter(next_moves).most_common(1)[0][0]
                return most_common

        return None

    def get_ai_move(self):
        predicted = self.predict_user_move()

        if predicted:
            return COUNTER_MOVE[predicted]

        return random.choice(["rock", "paper", "scissors"])