import random

print("Welcome, let's play a game")
words = ['python', 'java', 'kotlin', 'javascript']
secretword = random.choice(words)
attempts = 6
guessed = []


guess = input("Guess a letter: ").lower()
while attempts > 0:
    your_word = ""
    for letter in secretword:
        if letter in guessed:
            your_word += letter
        else:
            your_word += "_"

    print(f"\nWord: {your_word}")

    if "_" not in your_word:
        print("\nYou guessed it! You Win")
        break
    
    guess = input("Guess a letter: ").lower()
    
    if guess in guessed:
        print(f"You have already guessed", {guess})
        continue

    guessed.append(guess)
    
    if guess in secretword:
        print("You guessed right letter.")
    else:
        attempts -= 1
        print("You did not guess correct. You lose a life")
    print(f"Attempts left: ", attempts)
        
if attempts == 0:
    print("You lose. The correct answer is: ", secretword)
