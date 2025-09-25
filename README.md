
#  Rock-Paper-Scissors AI

[![Python](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Made with VS Code](https://img.shields.io/badge/Made%20with-VS%20Code-1f425f.svg)](https://code.visualstudio.com/)

A Python implementation of the classic **Rock-Paper-Scissors** game with a twist —  
an AI opponent that learns from player patterns using probabilities and a Markov chain–style predictor.

---

##  Features
- Play Rock-Paper-Scissors against the computer.
- Two AI modes:
  - **Random AI**: Computer picks moves randomly.
  - **Learning AI**: Tracks player moves, predicts patterns, and counters intelligently.
- Epsilon-greedy strategy: Adds randomness so the AI doesn’t become too predictable.
- Score tracking with win/loss/tie counts.
- Exit anytime with `q`.

---

##  Tech Stack
- **Language:** Python 3.10+
- **Modules:** 
  - `random` (built-in, for AI decisions)
- **Editor:** VS Code (recommended)

---

##  Getting Started

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/rock-paper-scissors-ai.git
cd rock-paper-scissors-ai
````

### 2. Run the Game

```bash
python rock_paper_scissors_ai.py
```

or (depending on your system):

```bash
python3 rock_paper_scissors_ai.py
```

---

##  How to Play

* Enter your choice:

  * `r` or `rock` → Rock
  * `p` or `paper` → Paper
  * `s` or `scissors` → Scissors
  * `q` → Quit the game
* The computer will respond with either a random or learned move.
* The score updates after each round.

---

##  AI Logic

* **Random AI:** Uses `random.choice()` to select moves.
* **Learning AI:**

  * Tracks player move frequencies.
  * Uses a **Markov chain approach**: predicts next move based on the last move.
  * Applies **epsilon-greedy strategy** for balanced prediction vs. randomness.
  * Chooses the counter to the predicted move.

---

##  Project Structure

```
rock-paper-scissors-ai/
│── RPS.py   # Main game file
│── README.md                   # Project documentation
```

---

##  Example Gameplay

```
 Welcome to Smart Rock-Paper-Scissors!
The AI will try to learn your habits...
Type 'q' to quit.

Choose rock (r), paper (p), scissors (s) or quit (q): r
You: rock | Computer: paper →  Computer wins this round.
Score → You: 0 | Computer: 1 | Ties: 0
```

---

---

##  Acknowledgments

* Built as a first Python project to learn control flow, loops, and AI basics.
* Inspired by experimenting with simple game logic and probability-based predictions.

```
