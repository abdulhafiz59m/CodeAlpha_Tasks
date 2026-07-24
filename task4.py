# Function to generate chatbot responses
def chatbot_response(user_input):

    # Convert input to lowercase
    user_input = user_input.lower()

    if user_input == "hello" or user_input == "hi":
        return "Hi!"

    elif user_input == "how are you":
        return "I'm fine, thanks!"

    elif user_input == "bye":
        return "Goodbye!"

    else:
        return "Sorry, I don't understand."


# Welcome message
print("🤖 Basic Chatbot")
print("Type 'bye' to exit the chatbot.")

# Chat loop
while True:

    user_input = input("You: ")

    response = chatbot_response(user_input)

    print("Bot:", response)

    # Stop the chatbot when the user says bye
    if user_input.lower() == "bye":
        break
