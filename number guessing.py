# Number Guessing Game
secret = 27
attempts = 5
guess_count = 0
won = False

print("Welcome to the Number Guessing Game!")
print("Guess the secret number between 1 and 50")
print("You have only 5 attempts .\n")

while guess_count < attempts:
    guess = int(input("Enter your guess: "))
    guess_count += 1

    if guess < secret :
        print("congratulations! You guessed it right.")
    won = True
    break
else:
    difference = abs(secret - guess)

    #Hint system 
if difference <= 20: 
    print("ice cold!")
elif difference > 10:
    print("cold!")   
else:
    print("hot!")


 # remaining hearts using for the loops.
 hearts = attempts - guess_count
print("remaining ❤️: ", end="")   
for i in range(hearts):
    print("❤️", end="")

    print("\nGame Over! The secret number was:", secret)

  # win /lose message
if not won:
    print("Better luck next time!")       