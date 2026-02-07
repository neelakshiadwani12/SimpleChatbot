import random

print("🤖 Chatbot: Hi! I am your chatbot. Type 'bye' to exit.")

responses = {
    "hello": ["Hi there!", "Hello!", "Hey 👋"],
    "how are you": ["I'm good!", "Doing great 😄", "All fine!"],
    "name": ["I am a simple chatbot 🤖"],
    "help": ["I can chat with you!", "Ask me simple questions."],
    "bye": ["Goodbye!", "See you soon 👋"]
}

while True:
    user_input = input("You: ").lower()

    if user_input == "bye":
        print("🤖 Chatbot:", random.choice(responses["bye"]))
        break

    found = False
    for key in responses:
        if key in user_input:
            print("🤖 Chatbot:", random.choice(responses[key]))
            found = True
            break

    if not found:
        print("🤖 Chatbot: Sorry, I don't understand that.")
