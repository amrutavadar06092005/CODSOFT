# Rule-Based Chatbot

print("=" * 40)
print("      WELCOME TO CHATBOT")
print("=" * 40)
print("Type 'bye' to exit the chatbot.\n")

while True:
    user = input("You: ").lower().strip()

    if user in ["hello", "hi", "hey"]:
        print("Bot: Hello! How can I help you?")

    elif user == "how are you":
        print("Bot: I am fine. Thank you for asking!")

    elif user == "what is your name":
        print("Bot: My name is CodSoft ChatBot.")

    elif user == "who created you":
        print("Bot: I was created using Python.")

    elif user == "what can you do":
        print("Bot: I can answer simple questions and chat with you.")

    elif user == "help":
        print("Bot: You can ask me questions like:")
        print("     - Hello")
        print("     - How are you")
        print("     - What is your name")
        print("     - Who created you")
        print("     - What can you do")

    elif user == "thank you":
        print("Bot: You're welcome!")

    elif user == "good morning":
        print("Bot: Good Morning! Have a great day.")

    elif user == "good afternoon":
        print("Bot: Good Afternoon!")

    elif user == "good evening":
        print("Bot: Good Evening!")

    elif user == "bye":
        print("Bot: Goodbye! Have a nice day.")
        break

    else:
        print("Bot: Sorry, I don't understand that. Type 'help' for available commands.")