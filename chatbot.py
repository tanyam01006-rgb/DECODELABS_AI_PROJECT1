# ============================================================
# DecodeLabs - Artificial Intelligence Project 1
# Rule-Based AI Chatbot
# ============================================================

print("=" * 50)
print("        🤖 WELCOME TO THE AI CHATBOT")
print("=" * 50)
print("Hello! I am a simple Rule-Based AI Chatbot.")
print("You can ask me questions or just have a conversation.")
print("Type 'bye', 'exit', or 'quit' to end the chat.")
print("=" * 50)

while True:

    user_input = input("\nYou: ").lower().strip()

    # --------------------------------------------------------
    # Exit Commands
    # --------------------------------------------------------
    if user_input in ["bye", "exit", "quit"]:
        print("Bot: Goodbye! 👋 Keep learning and exploring AI! 🚀")
        break

    # --------------------------------------------------------
    # Greetings
    # --------------------------------------------------------
    elif user_input in ["hello", "hi", "hey", "hii", "hai"]:
        print("Bot: Hello! 😊 How can I help you today?")

    elif user_input in ["good morning", "morning"]:
        print("Bot: Good morning! ☀️ Have a wonderful day!")

    elif user_input in ["good evening", "evening"]:
        print("Bot: Good evening! 🌆 How can I help you?")

    # --------------------------------------------------------
    # Asking About the Chatbot
    # --------------------------------------------------------
    elif user_input in ["what is your name", "your name", "who are you"]:
        print("Bot: I am a Rule-Based AI Chatbot created for DecodeLabs Project 1. 🤖")

    elif user_input in ["how are you", "how are you doing"]:
        print("Bot: I'm doing great! Thanks for asking. 😊")

    elif user_input in ["what can you do", "your capabilities"]:
        print("Bot: I can respond to predefined questions using Python rules and decision-making logic.")

    elif user_input in ["who created you", "who made you"]:
        print("Bot: I was created as part of an Artificial Intelligence project for DecodeLabs.")

    # --------------------------------------------------------
    # AI / Learning Questions
    # --------------------------------------------------------
    elif user_input in ["what is ai", "what is artificial intelligence"]:
        print("Bot: Artificial Intelligence is the ability of machines to perform tasks that normally require human intelligence.")

    elif user_input in ["what is machine learning", "define machine learning"]:
        print("Bot: Machine Learning is a branch of AI where computers learn patterns from data and make predictions or decisions.")

    elif user_input in ["what is python", "tell me about python"]:
        print("Bot: Python is a popular programming language widely used in AI, Machine Learning, Data Science, and software development.")

    # --------------------------------------------------------
    # Fun Responses
    # --------------------------------------------------------
    elif user_input in ["tell me a joke", "joke"]:
        print("Bot: Why did the computer go to the doctor? Because it had a virus! 😂")

    elif user_input in ["thank you", "thanks", "thankyou"]:
        print("Bot: You're welcome! 😊")

    # --------------------------------------------------------
    # Help
    # --------------------------------------------------------
    elif user_input == "help":
        print("Bot: You can try questions such as:")
        print("- Hello")
        print("- How are you?")
        print("- What is your name?")
        print("- What can you do?")
        print("- What is AI?")
        print("- What is Machine Learning?")
        print("- What is Python?")
        print("- Tell me a joke")
        print("- Thank you")
        print("- Bye")

    # --------------------------------------------------------
    # Unknown Input
    # --------------------------------------------------------
    else:
        print("Bot: Sorry, I don't understand that yet. 🤔")
        print("Bot: Type 'help' to see some things you can ask me.")