import random

easy = ["zoo","tiger","exams","money","pen","study","gate","cage"]
medium = ["python","myself","banana","group","burger","code","medium","stairs"]
hard = ["programming","television","boxing","lazyness","debugging","running","badminton"]

print("--Welcome To Password Guesssing Game--")
level = input("Chhose The Difficulty Level(easy,mediumand hard ) =").lower()
if level == "easy":
    secret = random.choice(easy)
elif level == "medium":
    secret = random.choice(medium)
elif level == "hard":
    secret = random.choice(hard)
else:
    print("Invalid Choice.Defualting to easy level.")
    secret = random.choice(easy)

attempt = 0
print("\nGuess The Password")


while True:
    guess = input('Enter Your Guess:').lower()
    attempt+=1

    if guess == secret:
        print(f"Congratulatin You Have Guessed The Correct Word in {attempt} Attempts ")
        break
    hint = ""

    for i in range(len(secret)):
        if i< len(guess) and guess[i] == secret[i]:
            hint+=guess[i]
        else:
            hint += "_"
    print("Hint: ",hint)
print("Game Over!")
