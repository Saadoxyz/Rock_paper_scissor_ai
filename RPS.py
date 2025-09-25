# rock_paper_scissors_smart.py
import random

MOVES = ['rock', 'paper', 'scissors']
BEATS = {'rock': 'scissors', 'paper': 'rock', 'scissors': 'paper'}
COUNTER = {v: k for k, v in BEATS.items()}


def get_user_choice():
    aliases = {
        'r': 'rock', 'rock': 'rock',
        'p': 'paper', 'paper': 'paper',
        's': 'scissors', 'scissors': 'scissors'
    }
    while True:
        user = input("Choose rock (r), paper (p), scissors (s) or quit (q): ").strip().lower()
        if user in ('q', 'quit', 'exit'):
            return None
        if user in aliases:
            return aliases[user]
        print("Invalid input. Try again.")


def decide_winner(user, comp):
    if user == comp:
        return 'tie'
    if BEATS[user] == comp:
        return 'user'
    return 'comp'


def ai_choice_markov(transitions, last_move, epsilon=0.1):
    """Predict user's next move based on last move using transition counts."""
    if last_move is None or last_move not in transitions:
        # No history → pick random
        return random.choice(MOVES)

    # With epsilon probability → random explore
    if random.random() < epsilon:
        return random.choice(MOVES)

    # Get transition counts from last move
    next_counts = transitions[last_move]
    total = sum(next_counts.values())
    if total == 0:
        return random.choice(MOVES)

    # Weighted prediction of next move
    weights = [next_counts[m] + 1 for m in MOVES]
    predicted = random.choices(MOVES, weights=weights, k=1)[0]

    # Play counter
    return COUNTER[predicted]


def play(epsilon=0.1):
    score = {'user': 0, 'comp': 0, 'ties': 0}
    transitions = {m: {mm: 0 for mm in MOVES} for m in MOVES}
    last_move = None

    print("Smarter Rock-Paper-Scissors (Markov AI)")
    print("The AI predicts your *next move* from your patterns!")
    print("Type 'q' to quit.\n")

    while True:
        user_choice = get_user_choice()
        if user_choice is None:
            print("\nFinal Score → You: {user} | Computer: {comp} | Ties: {tie}".format(
                user=score['user'], comp=score['comp'], tie=score['ties']
            ))
            print("Thanks for playing!")
            break

        # AI chooses
        comp_choice = ai_choice_markov(transitions, last_move, epsilon)

        # Outcome
        result = decide_winner(user_choice, comp_choice)
        if result == 'user':
            score['user'] += 1
            outcome = " You win!"
        elif result == 'comp':
            score['comp'] += 1
            outcome = " Computer wins!"
        else:
            score['ties'] += 1
            outcome = " Tie."

        print(f"You: {user_choice} | Computer: {comp_choice} → {outcome}")
        print(f"Score → You: {score['user']} | Computer: {score['comp']} | Ties: {score['ties']}\n")

        # Update transitions (learn pattern)
        if last_move is not None:
            transitions[last_move][user_choice] += 1
        last_move = user_choice


if __name__ == "__main__":
    play(epsilon=0.12)
