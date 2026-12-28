# Virtual AI Assistant – Mini Alexa

A Python-based, terminal-operated virtual assistant developed as part of my AI internship at **Nexbridge Technologies**.

The project focuses on developing a simple assistant that can interact with users through text commands and perform different tasks. It combines basic Python programming concepts with introductory AI concepts such as rule-based decision-making and a simplified perceptron model.

The assistant works offline and uses predefined commands to identify user requests and execute the corresponding functions.

## 1. Project Overview

Mini Alexa is designed to perform everyday tasks through a command-based interface. When the program starts, it asks the user for their name and displays a personalized welcome message.

The user can then enter commands to access different features, such as checking the date and time, performing calculations, receiving random content or playing a number guessing game.

The project is divided into multiple Python files, with each file responsible for a particular functionality. The main program connects these modules and manages the interaction between the user and the assistant.

## 2. Features and Functionalities

The following features have been implemented in the project:

**1. Personalized Greeting**

The assistant asks the user for their name when the program starts and uses it to display a personalized welcome message. The name is stored during the session.

**2. Date and Time**

Displays the current system date and time using Python's `datetime` module. The date and time are formatted for easy readability.

**3. Calculator**

Performs four basic arithmetic operations:
- Addition
- Subtraction
- Multiplication
- Division

It also handles invalid calculation formats and prevents division by zero.

**4. Random Quotes, Jokes and Facts**

The assistant contains predefined lists of motivational quotes, jokes and interesting facts. Whenever the user requests one of these, an item is selected randomly using Python's `random` module.

**5. Number Guessing Game**

A simple interactive game in which the assistant generates a random number between 1 and 20. The user gets five attempts to guess the number, with hints indicating whether the guess is too high or too low.

**6. Activity Recommendation**

The assistant suggests activities depending on the current time of day. Different conditions are used for morning, afternoon, evening and late-night recommendations.

**7. Perceptron Demonstration**

A simplified artificial neuron is implemented to demonstrate how a perceptron works. The user enters three numerical inputs, which are processed using fixed weights and a bias to calculate the final output.

**8. Help Menu**

Displays the available commands and a short description of each feature, allowing users to understand how to interact with the assistant.

**9. Exit and Fallback Handling**

The assistant recognizes commands such as `exit`, `quit` and `bye` to terminate the program. If an unknown command is entered, it displays a message asking the user to refer to the help menu.

## 3. Technologies and Python Concepts Used

**Technologies:**
- Programming Language: Python
- Code Editor: Visual Studio Code (VS Code)
- Built-in Modules: `datetime`, `random`
- Python Standard Library

**Python concepts used during development:**
- Functions and return statements
- Importing and working with multiple Python modules
- Conditional statements (`if`, `elif`, `else`)
- Loops (`while` and `for`)
- Lists and random selection
- User input and formatted output
- Exception handling using `try` and `except`
- String methods and input processing

These concepts were used to build the individual features and connect them into one working application.

## 4. Project Structure

The project is divided into separate Python files to keep the code organized and make individual functionalities easier to understand, test and maintain.

```text
Virtual-AI-Assistant/
│
├── main.py
├── greetings.py
├── datetime_utils.py
├── calculator.py
├── content.py
├── game.py
├── ai_concepts.py
├── help_menu.py
└── README.md
```

### Description of Files

| File | Description |
|---|---|
| `main.py` | Main program. Handles user input, identifies commands and connects the different modules. |
| `greetings.py` | Collects the user's name and generates personalized greetings. |
| `datetime_utils.py` | Retrieves and formats the current date and time. |
| `calculator.py` | Contains the logic for basic arithmetic operations and error handling. |
| `content.py` | Stores predefined quotes, jokes and facts and returns a random selection. |
| `game.py` | Contains the logic for the number guessing game. |
| `ai_concepts.py` | Implements the time-based activity recommendation and perceptron demonstration. |
| `help_menu.py` | Displays the list of commands supported by the assistant. |

## 5. Working of the Assistant

The program starts by displaying its title and asking the user for their name. After displaying the welcome message, it enters a continuous loop where it waits for user input.

The entered command is converted to lowercase and processed using conditional statements. Based on the command, the corresponding function from the required Python module is called.

For example:
- Entering `time` calls the function that retrieves the current time.
- Entering `calculate 5 + 3` calls the calculator function.
- Entering `game` starts the number guessing game.
- Entering `recommend` provides an activity suggestion.
- Entering `help` displays all available commands.

This loop continues until the user enters an exit command. If the entered command does not match any supported command, the assistant provides a fallback response.

## 6. AI Concepts Implemented

### A. Rule-Based Decision-Making

The activity recommendation feature demonstrates a basic rule-based system.

It retrieves the current hour from the system and checks it against predefined time intervals using conditional statements. Depending on the result, the assistant provides a suitable activity suggestion.

This demonstrates how a system can make decisions based on predefined rules without requiring a trained machine learning model.

### B. Simplified Perceptron Model

The project also includes a basic demonstration of a perceptron, which is one of the simplest models of an artificial neuron.

It accepts three numerical inputs, applies fixed weights and adds a bias to calculate the weighted sum.

The calculation is performed using:

**S = (x₁ × w₁) + (x₂ × w₂) + (x₃ × w₃) + b**

Where:
- `x₁, x₂, x₃` represent the input values.
- `w₁, w₂, w₃` represent the corresponding weights.
- `b` represents the bias.

A step activation function is then applied:

- If the weighted sum is greater than 0, the output is 1.
- If the weighted sum is less than or equal to 0, the output is 0.

The model uses fixed weights and does not involve training or learning from a dataset. Its purpose is to demonstrate the basic working of an artificial neuron.

## 7. How to Run the Project

### Requirements

- Python installed on the system.
- Visual Studio Code or another Python-compatible code editor.

### Execution Steps

1. Open the `Virtual-AI-Assistant` project folder in VS Code.
2. Open the integrated terminal.
3. Make sure the terminal is inside the project directory.
4. Run the following command:

```bash
py main.py
```

5. Enter your name when prompted.
6. Type `help` to view the available commands.

No additional Python packages need to be installed.

## 8. Available Commands

| Command | Function |
|---|---|
| `hello` | Displays a personalized greeting. |
| `date` | Displays the current date. |
| `time` | Displays the current time. |
| `calculate 5 + 3` | Performs a mathematical calculation. |
| `quote` | Displays a random motivational quote. |
| `joke` | Displays a random joke. |
| `fact` | Displays a random fact. |
| `game` | Starts the number guessing game. |
| `recommend` | Suggests an activity based on the current time. |
| `perceptron` | Runs the perceptron demonstration. |
| `help` | Displays the help menu. |
| `exit`, `quit`, `bye` | Exits the assistant. |

## 9. Testing

The different functionalities were tested individually and after integration into the main program.

Testing included:
- Checking all calculator operations with valid inputs.
- Entering invalid values and testing division by zero.
- Testing the guessing game for correct guesses, incorrect guesses and invalid inputs.
- Checking the activity recommendation feature.
- Testing the perceptron with inputs producing both possible outputs (0 and 1).
- Verifying the help menu and exit commands.
- Entering unsupported commands to check fallback handling.

The assistant was tested through multiple manual inputs to verify that the features worked as expected.

## 10. Project Demo

The following screenshots show the assistant running in the terminal and responding to user commands.

### Main Assistant Demo
![Mini Alexa Demo](screenshots/mini-alexa-demo.png)

### Help Menu
![Help Menu](screenshots/help-menu.png)

## 11. Limitations and Future Scope

The current version is intended as a basic offline virtual assistant. It has a few limitations:

- It accepts predefined text commands rather than understanding unrestricted natural language.
- Quotes, jokes and facts are stored locally.
- Activity recommendations are based on fixed conditions.
- The perceptron uses fixed weights and does not learn from data.
- The assistant does not support voice interaction or a graphical interface.

In the future, the project can be extended with voice-based interaction, a graphical user interface, improved command recognition and additional functionalities.

---
