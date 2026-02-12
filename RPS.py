# The example function below keeps track of the opponent's history and plays whatever the opponent played two plays ago. It is not a very good player so you will need to change the code to pass the challenge.

import random

def player(prev_play, opponent_history=[]):
    if prev_play != "":
        opponent_history.append(prev_play)

    # First move
    if len(opponent_history) < 5:
        return random.choice(["R", "P", "S"])

    # ---- Strategy 1: detect repeating pattern ----
    pattern_length = 3
    if len(opponent_history) > pattern_length:
        last_pattern = opponent_history[-pattern_length:]

        for i in range(len(opponent_history) - pattern_length - 1):
            if opponent_history[i:i+pattern_length] == last_pattern:
                predicted = opponent_history[i+pattern_length]
                return counter(predicted)

    # ---- Strategy 2: frequency analysis ----
    most_common = max(set(opponent_history), key=opponent_history.count)
    return counter(most_common)


def counter(move):
    return {"R": "P", "P": "S", "S": "R"}[move]
