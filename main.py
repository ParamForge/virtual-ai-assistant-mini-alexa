
from greetings import get_user_name, build_greeting
from datetime_utils import get_current_date, get_current_time
from calculator import calculate 
from content import get_random_fact, get_random_joke, get_random_quote
from game import play_guessing_game
from ai_concepts import recommend_activity, perceptron_demo
from help_menu import show_help

print("===================================")
print("       MINI ALEXA - VIRTUAL AI")
print("===================================")

user_name = get_user_name()
message = build_greeting(user_name)
print("Assistant:", message)

while True:
    user_input =input(f"{user_name}: ").strip().lower()

    if user_input == "hello":
        print("Assistant:", build_greeting(user_name))

    elif user_input == "date":
        print("Assistant: Today's date is", get_current_date())
        
    elif user_input == "time":
         print("Assistant: The current time is", get_current_time())
         
    elif user_input == "quote":
        print("Assistant:", get_random_quote())
        
    elif user_input == "joke":
        print("Assistant:", get_random_joke())
   
    elif user_input == "fact":
        print("Assistant:", get_random_fact())

    elif user_input == "game":
        print("Assistant: Let's play a game! Guess the number from 1 to 20")
        play_guessing_game()

    elif user_input == "recommend":
        print("Assistant:", recommend_activity())

    elif user_input == "perceptron":
        perceptron_demo()   

    elif user_input == "help":
        show_help()

    elif user_input.startswith("calculate "):
        try:
            parts = user_input.split()

            num1=float(parts[1])
            operator = parts[2]
            num2=float(parts[3])

            result = calculate(num1, num2, operator)

            if "Error" in str(result):
                print("Assistant:", result)
            else:
                print("Assistant: The result is", result)

        except(ValueError,IndexError):
            print("Assistant: Invalid calculation format!")

    elif user_input in ["exit", "quit", "bye"]:
       print(f"Assistant: Goodbye, {user_name}! Have a great day.")
       break

    else:
        print("Assistant: Sorry, I did not understand that...")
        print("Assistant: Type 'help' to see available commands.")