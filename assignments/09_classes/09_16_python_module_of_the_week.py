# 9-16 Python Module of the Week
# Module: random

# The random module generates random results.
# randint() picks a random number between two numbers.
# choice() picks a random item from a list.

from random import randint, choice

number = randint(1, 10)

print(f"Random number: {number}")

games = ['Minecraft', 'Roblox', 'Fortnite']

random_game = choice(games)

print(f"Random game: {random_game}")