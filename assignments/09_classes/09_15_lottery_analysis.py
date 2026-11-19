from random import sample

lottery_items = [
    1, 2, 3, 4, 5,
    6, 7, 8, 9, 10,
    'A', 'B', 'C', 'D', 'E'
]

my_ticket = [2, 5, 'A', 'C']

attempts = 0

while True:
    winning_ticket = sample(lottery_items, 4)

    attempts += 1

    if set(winning_ticket) == set(my_ticket):
        break

print(f"My ticket: {my_ticket}")
print(f"Winning ticket: {winning_ticket}")
print(f"It took {attempts} attempts to win.")