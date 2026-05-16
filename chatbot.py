print("🤖 Rule-Based Chatbot")
print("Type 'bye' to exit.\n")

while True:

    user_input = input("You: ").lower()

    if "hello" in user_input:
        print("Bot: Hello! How can I help you?")

    elif "hi" in user_input:
        print("Bot: Hi there!")

    elif "how are you" in user_input:
        print("Bot: I'm fine. Thanks for asking!")

    elif "your name" in user_input:
        print("Bot: I am a Rule-Based Chatbot.")

    elif "course" in user_input:
        print("Bot: We offer Python, AI, and Web Development courses.")

    elif "fees" in user_input:
        print("Bot: The fees depend on the selected course.")

    elif "location" in user_input:
        print("Bot: We are located in Hyderabad.")

    elif "contact" in user_input:
        print("Bot: You can contact us at support@gmail.com")

    elif "internship" in user_input:
        print("Bot: Yes! Internship certificates are available.")

    elif "bye" in user_input:
        print("Bot: Goodbye! Have a nice day.")
        break

    else:
        print("Bot: Sorry, I don't understand that.")