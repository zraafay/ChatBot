import random
from datetime import datetime

def get_weather():
    weather_options = ["It's sunny outside!", "It's rainy today.", "It's cloudy.", "It's snowing!"]
    return random.choice(weather_options)

def get_time():
    return datetime.now().strftime("%H:%M:%S")

def get_date():
    return datetime.now().strftime("%A, %B %d, %Y")

def tell_joke():
    jokes = [
        "Why did the computer need therapy? Because it had a hard drive!",
        "Why do programmers prefer dark mode? Because light attracts bugs!",
        "How many programmers does it take to change a light bulb? None, that's a hardware problem!"
    ]
    return random.choice(jokes)

def add_numbers():
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        return f"The sum is: {num1 + num2}"
    except ValueError:
        return "Invalid input. Please enter valid numbers."

def handle_request(task):
    if "weather" in task.lower():
        return get_weather()
    elif "time" in task.lower():
        return f"Current time is: {get_time()}"
    elif "date" in task.lower():
        return f"Today's date is: {get_date()}"
    elif "joke" in task.lower():
        return tell_joke()
    elif "add" in task.lower():
        return add_numbers()
    else:
        return "I'm sorry, I don't do that yet. Try asking about weather, time, date, jokes, or addition."

def main():
    name = input("Enter your name: ")
    print(f"Hello, {name}! I'm your AI assistant. What can I help you with?")
    
    while True:
        task = input("\nWhat would you like me to do? (weather/time/date/joke/add/quit) ")
        
        if "quit" in task.lower():
            print(f"Goodbye, {name}! Have a great day!")
            break
        
        response = handle_request(task)
        print(response)

if __name__ == "__main__":
    main()
