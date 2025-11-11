import random

def game():
    secret = random.randint(1, 100)

    while True:
        guess = int(input("Guess a number between 1 and 100: "))

        if guess == secret:
            print('You are winning the game!')
            break

        hint(secret, guess)

def hint(secret: int, guess: int):
    diff = guess - secret

    if diff > 15: print("Too high.")
    elif diff < -15: print("Too low.")
    else: print("Close.")


if __name__ == '__main__':
    game()



