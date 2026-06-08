from datetime import datetime,date

def chatbot_response(user_input):
    user_input = user_input.lower()

    # Rule 1: hello or hi
    if "hello" in user_input or "hi" in user_input:
        return "Hello! How can I help you today?"

    # Rule 2: Asking about chatbot
    elif "who are you" in user_input:
        return "I am a simple rule-based chatbot built with Python."

    # Rule 3: Asking about weather
    elif "weather" in user_input:
        return "I can't check live weather yet, but it's always sunny in my world!"

    # Rule 4: Asking about time
    elif "time" in user_input:
        now=datetime.now()
        return now.strftime("%H:%M:%S")
    
    # Rule 5: Asking about date
    elif "date" in user_input:
        return date.today()

    # Rule 6: Exit
    elif "bye" in user_input or "exit" in user_input:
        return "Goodbye! Have a great day."

    # Default response
    else:
        return "Sorry, I don't understand that. Try asking something else."
    
print("Chatbot: Hello! Type 'bye' to exit.")
while True:
    user_input = input("chat: ")
    response = chatbot_response(user_input)
    print("Chatbot:", response)
    if "bye" in user_input.lower() or "exit" in user_input.lower():
        break