import random

print("Hello world!")

Space = " "

print(random.randint(1, 100))

print(Space)

print("Guess the numberr")

print(Space)
print(Space)

print("Guess a number from 1 - 100")
print(
    "You will keep getting hints of if the number chosen randomly by the computer is lower or higher than the one you guessed.")
print("Lets see in how many tries can you guess the number")

secret_num = random.randint(1, 100)
tries = 0
guess = None

while guess != secret_num:
    guess = int(input("Enter a number: "))
    tries += 1
    if guess < secret_num:
        print("Try with a greater number")
    if guess > secret_num:
        print("Try with a smaller number")
    if guess == secret_num:
        print("You guessedd itt!!")


def num_tries():
    print(f"You guessed it in {tries} tries")
    return tries


num_tries()



