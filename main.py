#Guess the number
print("Guess the Number")

# Ask one player to enter the secret number
number=int(input("Enter the secret number:")) #Take input from the user
guess=0 #set it to 0 so we can compare the high and low

# Keep asking until the correct number is guessed

while guess != number:
    guess=int(input("Guess the number:"))
# Check if the guess is less than the secret number
    if guess<number:
        print("Your guess is Low, Try Again")
    elif guess>number:
        print("Your guess is high, Try Again")
    else:
        print("You guessed it right, congrats!")

print("--------------------------------------------------")

#Word Scramble
print("The Word Scramble")
#List of words
words=['python','javascript','java','automation','pytest','guvi','selenium']
print(words)

# Select a word (change the index to use a different word)
word = words[0]

# Manually scrambled word
scrambled = "nohtyp"
print("Unscramble the word:", scrambled)

# Keep asking until the correct answer is entered
while True:
    guess = input("Enter your guess: ")

    if guess == word:
        print("Congratulations! You guessed the correct word.")
        break
    else:
        print("Wrong guess! Try again.")

print("--------------------------------------------------")