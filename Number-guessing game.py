import random

number = random.randint(1, 100)  # Computer picks a number
print("Guess a number between 1 and 100")
attempts = 0

while True:
    guess = int(input("Enter your guess "))
    if guess == number:
        print("Yay! You guessed right!")
        break
    elif guess > number:
        print("Guess is too high")
        attempts += 1
    elif guess < number:
        print("Guess is too low")
        attempts += 1

print("Number of attempts = ", attempts +1)
