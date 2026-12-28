import random

def play_guessing_game():

    secret_number = random.randint(1,20)
    attempts = 5

    for attempt in range(attempts):

       try:
        guess = int(input("Guess the number: "))
       except ValueError:
        print("Please enter a valid number!")
        continue

       if guess == secret_number:
        print("Correct! YOU WON!")
        break

       elif guess < secret_number:
        print("Too Low! Try a higher number.")

       else :
        print("Too High! Try a lower number.")

    else: 
      print("Game over! The number was ", secret_number)
