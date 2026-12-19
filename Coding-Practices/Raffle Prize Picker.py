# 🏆 Raffle Prize Picker — Challenge Steps
#
# 1. Ask how many people are entering the raffle (at least 3 names).
# 2. Use a loop to collect their names into a list.
# 3. Ask for exactly 3 prize names (in order) and store them in a list.
# 4. Randomly pick 3 different winners from the participant list.
# 5. Print out who wins which prize and make sure the final one
#    is clearly marked as the Grand Prize. 🏆
#
# Hint: Use loops, lists, and a tool that picks random items without repeats.

import random


participants = []
prizes = []

def get_participant_count() -> int:
    while True:
        raw = input("How many want to participate in the Jam? ")
        try:
            p_count = int(raw)
        except ValueError:
            print("Enter a valid whole number.")
            continue

        if p_count <= 0:
            print("Must be at least 1.")
            continue
        return p_count

pcount = get_participant_count()
while pcount < 3:
    print("We need at least 3 participants")
    pcount = get_participant_count()

for i in range(pcount):
    name = input(f"Participant {i + 1} name: ").strip()
    participants.append(name)

for i in range(3):
    prize = input(f"Enter {i+1}st prize")
    prizes.append(prize)

for i in prizes:
    winner = random.choice(participants)
    participants.remove(winner)
    if i == prizes[0]:
        print(f"The Grand price goes to {winner}")
    else:
        print(f"{winner} won a {i} - the {prizes.index(i)+1} prize")


### Better code 
import random

participants = []
prizes = []

def get_participant_count() -> int:
    while True:
        raw = input("How many want to participate in the Jam? ")
        try:
            p_count = int(raw)
        except ValueError:
            print("Enter a valid whole number.")
            continue

        if p_count < 3:
            print("We need at least 3 participants.")
            continue

        return p_count

pcount = get_participant_count()

for i in range(pcount):
    while True:
        name = input(f"Participant {i + 1} name: ").strip()
        if name:
            participants.append(name)
            break
        print("Name cannot be empty.")

ordinals = ("1st", "2nd", "3rd")
for i in range(3):
    prize = input(f"Enter {ordinals[i]} prize: ").strip()
    prizes.append(prize)

winners = random.sample(participants, k=3)

for idx, (prize, winner) in enumerate(zip(prizes, winners), start=1):
    if idx == len(prizes):
        print(f"🏆 Grand Prize ({prize}): {winner}")
    else:
        print(f"Prize {idx} ({prize}): {winner}")
