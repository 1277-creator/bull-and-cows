"""
projekt_2.py: Bulls & Cows
autor: Kuba
"""

import random


def generate_number():
    numbers = list("0123456789")

    first = random.choice(numbers[1:])  # první číslice nesmí být 0
    numbers.remove(first)

    result = first

    for _ in range(3):
        digit = random.choice(numbers)
        result += digit
        numbers.remove(digit)

    return result


def validate_guess(guess):
    if not guess.isdigit():
        return False

    if len(guess) != 4:
        return False

    if guess[0] == "0":
        return False

    if len(set(guess)) != 4:
        return False

    return True


def evaluate(secret, guess):
    bulls = 0
    cows = 0

    for i in range(4):
        if guess[i] == secret[i]:
            bulls += 1
        elif guess[i] in secret:
            cows += 1

    return bulls, cows


print("Hi there!")
print("-----------------------------------------------")
print("I've generated a random 4 digit number for you.")
print("Let's play a bulls and cows game.")
print("-----------------------------------------------")

secret_number = generate_number()
attempts = 0

while True:
    guess = input("Enter a number: ")

    if not validate_guess(guess):
        print("Invalid input! Enter a 4-digit number with unique digits.")
        continue

    attempts += 1

    bulls, cows = evaluate(secret_number, guess)

    bull_word = "bull" if bulls == 1 else "bulls"
    cow_word = "cow" if cows == 1 else "cows"

    print(f"{bulls} {bull_word}, {cows} {cow_word}")

    if bulls == 4:
        print("-----------------------------------------------")
        print(f"Correct, you've guessed the right number")
        print(f"in {attempts} guesses!")
        print("-----------------------------------------------")
        print("That's amazing!")
        break
