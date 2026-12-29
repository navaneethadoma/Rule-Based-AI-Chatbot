
# Rule-Based AI Chatbot

responses = {
    "hello": "Bot: Hi!",
    "hi": "Bot: Hello!",
    "hey": "Bot: Hey there!",
    "good morning": "Bot: Good morning!",
    "how are you": "Bot: I am fine!",
    "what is your name": "Bot: I am a chatbot!",
    "what can you do": "Bot: I can answer simple questions!",
    "thank you": "Bot: You are welcome!"
}

print("Bot: Hello! Welcome to my chatbot.")
print("Bot: Type 'bye' to exit.")

while True:
    message = input("You: ")

    # Clean the user input
    clean_message = message.lower().strip()

    # Exit condition
    if clean_message == "bye":
        print("Bot: Goodbye! Have a nice day!")
        break

    # Check the knowledge base
    if clean_message in responses:
        print(responses[clean_message])

    # Handle unknown messages
    else:
        print("Bot: Sorry, I don't understand.")
