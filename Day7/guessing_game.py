# number guessing game

secret = 5
guess_count = 0
guess_limit = 5
while guess_count < guess_limit:
    guess = int(input("guess the secret number : "))
    guess_count += 1
    if guess == secret:
        print("Wow, your guess is correct!")
        break 

    elif guess > secret:
        print("Too high!")

    else:
        print("too low!")
else:
    print("you lost!")
print(guess_count)
