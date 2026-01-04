import random


def get_int(prompt: str) -> int:
    while True:
        text = input(prompt).strip()
        if text == "":
            print("You didn't type anything. Please enter a number.\n")
            continue
        try:
            return int(text)
        except ValueError:
            print("That's not a valid number. Try again.\n")


secret = random.randint(1, 100)
attempts = 0
max_attempts = 10

print("Guess the number (1 to 100).")
print(f"You have {max_attempts} attempts.\n")

while attempts < max_attempts:
    guess = get_int("Your guess: ")

    # optional: range check (recommended)
    if guess < 1 or guess > 100:
        print("Out of range. Enter a number from 1 to 100.\n")
        continue

    attempts += 1

    if guess < secret:
        print("Too low.\n")
    elif guess > secret:
        print("Too high.\n")
    else:
        print(f"Correct! You guessed it in {attempts} attempts.")
        break
else:
    print(f"Game over! The number was {secret}.")
