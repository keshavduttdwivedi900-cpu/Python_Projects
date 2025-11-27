import random

easy_words = ["apple", "banana", "cherry", "date", "elderberry"]
medium_words = ["orange", "pear", "plum", "raspberry", "strawberry"]
hard_words = ["watermelon", "pineapple", "mango", "kiwi", "pineapple"]

print("Welcome to the Guessing Game!")
print("Choose a difficulty level:easy,medium or hard")

level = input('Enter difficulty:').lower()
if level == "easy":
    secret_word = random.choice(easy_words)
elif level == "medium":
    secret_word = random.choice(medium_words)
elif level == "hard":
    secret_word = random.choice(hard_words)
else:
    print("Invalid choice. Defaulting to easy level")
    secret_word = random.choice(easy_words)
    
attempts = 0    
print("\nGuess the secret password")
while True:
    guess = input("Enter your guess: ").lower()
    attempts += 1
    if guess == secret_word:
        print(f"Congratulations! You guessed the word in {attempts} attempts!")
        break
    elif guess in secret_word:
        print("You're getting closer! Try again.")
    else:
        print("That's not quite right. Keep trying!")
        
    hint = ""
    for i in range(len(secret_word)):
        if i < len(guess) and guess[i] == secret_word[i]:
            hint += guess[i]
        else:
            hint += "_"
    print(f"Hint: {hint}")
    
    if attempts >= 5:
        print(f"Sorry, you've used all your attempts. The secret word was {secret_word}")
        break
    print("Game Over")