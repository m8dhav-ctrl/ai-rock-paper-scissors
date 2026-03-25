# 🧠 AI-Based Rock Paper Scissors Game

## 📌 Overview
This is a command-line Rock-Paper-Scissors game where the computer uses an AI model to predict the player's next move based on historical patterns.

---

## 🚀 Features
- 🎮 Interactive CLI-based gameplay
- 🤖 AI opponent using **Markov Chain prediction**
- 📊 Learns player behavior over time
- 🏆 Score tracking system
- 🔁 Multi-round (Best-of-N) gameplay
- 🔍 Displays AI predictions in real-time

---

## 🧠 How the AI Works
The AI uses a **first-order Markov model**:
- Tracks sequences of user moves
- Learns transition patterns (e.g., rock → paper)
- Predicts the next move based on previous behavior
- Selects the optimal counter move

---

## 🛠️ Tech Stack
- Python
- Collections module (`Counter`, `defaultdict`)

---

## ▶️ How to Run

```bash
# Clone the repo
git clone https://github.com/<your-username>/ai-rock-paper-scissors.git

# Navigate into the folder
cd ai-rock-paper-scissors

# (Optional) Create virtual environment
python -m venv venv
venv\Scripts\activate   # Windows

# Install dependencies
pip install -r requirements.txt

# Run the game
python main.py