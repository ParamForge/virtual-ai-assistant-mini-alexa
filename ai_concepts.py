import datetime

def recommend_activity():

    current_hour=datetime.datetime.now().hour

    if 5 <= current_hour < 12:
        return "Good morning! Time for Breakfast."

    elif 12 <= current_hour < 17:
         return "Good afternoon! Time for Lunch or a Break."

    elif 17 <= current_hour < 21:
        return "Good evening! Time for Exercise or hobbies."

    else:
        return "It's Late! Time to relax and get some rest"


def perceptron_demo():

    print("Let's test a simple artificial neuron!")

    x1 = float(input("Enter Number 1: "))
    x2 = float(input("Enter Number 2: "))
    x3 = float(input("Enter Number 3: "))

    w1 = 0.5
    w2 = 0.4
    w3 = 0.2
    bias = -2

    weighted_sum = (x1 * w1) + (x2 * w2) + (x3 * w3) + bias

    if weighted_sum > 0:
        output = 1
    else: 
        output = 0

    print("Weighted Sum: ", weighted_sum)
    print("Perceptron Output: ", output)

    return output


