import os

name = input("Enter your name: ")

script_dir = os.path.dirname(__file__)
states_file = os.path.join(script_dir, "states.txt")
with open(states_file, "r", encoding="utf-8") as f:
    valid_states = {line.strip().title() for line in f if line.strip()}

while True:
    state = input("Which U.S. state do you live in? ")
    normalized_state = state.strip().title()
    if normalized_state in valid_states:
        break
    print("That state spelling looks wrong. Please enter your state again.")

print(f"hello {name} from {normalized_state}")
