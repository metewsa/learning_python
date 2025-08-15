import random

def guess(x):
    random_number = random.randint(1, x)
    guess = 0
    while guess != random_number:
        guess = int(input(f"Guess a numbere between 1 and {x}\n"))
        
        if guess < random_number:
            print("guess is too low")
        elif guess > random_number:
            print("gueess is too high")
        else:
            print(f"GOOD JOB YOU GUESSED THE NUMBER")


def computer_guess(x):
    low = 1
    high = x

    feedback = ''

    while feedback != 'c':
        if low != high:
            guess = random.randint(low, high)
        else:
            guess = low
        
        feedback = input(f"Is {guess} correct (C), too high (H) or too low (L)").lower()
        if feedback == 'h':
            high = guess - 1
        elif feedback == 'l':
            low = guess + 1
        
    print(f"yayyy! the computer guessed you number! ({guess}) ")

computer_guess(100)