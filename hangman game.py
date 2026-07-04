import random

words = ["python","computer","program","computer","keyboard","database"]
word = random.choice(words)
guessed = []
attempts = 6

print("Welcome to Hangman!")

while attempts>0:
    display = ""
    for letter in word:
        if letter in guessed:
            display+= letter
        else:
            display += "_"
    print(display)
    if"_" not in display:
        print("You Won!")
        break

    guess = input("Guess a letter:")
    if guess in guessed:
        print("Already guessed!")
    elif guess in word:
        guessed.append(guess)
    else:
        attempts -= 1
        print(f"Wrong!{attempts} attempts")
else:
    print(f"You lost! The word was:{word} ")
     
