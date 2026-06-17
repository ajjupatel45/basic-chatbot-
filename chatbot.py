def chatbot():
    print("=== Welcome to the Chatbot ===")
    print("Type 'bye' to exit.\n")

    while True:
        user = input("You: ").strip().lower()

        if user == "hello":
            print("Bot: Hi! How can I help you?")

        elif user == "how are you":
            print("Bot: I'm fine, thanks for asking!")

        elif user == "bye":
            print("Bot: Goodbye! Have a great day!")
            break

        else:
            print("Bot: Sorry, I don't understand that.")

# Run the chatbot
chatbot()