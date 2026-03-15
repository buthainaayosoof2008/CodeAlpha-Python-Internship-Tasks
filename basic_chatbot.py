# Basic Chatbot Program

def chatbot():
    print("Simple Chatbot")
    print("Type 'bye' to end the chat")

    while True:
        user_input = input("You: ").lower()

        if user_input == "hello":
            print("Bot: Hi!")
        elif user_input == "how are you":
            print("Bot: I'm fine, thanks!")
        elif user_input == "bye":
            print("Bot: Goodbye!")
            break
        else:
            print("Bot: I don't understand.")

# Run the chatbot
chatbot()