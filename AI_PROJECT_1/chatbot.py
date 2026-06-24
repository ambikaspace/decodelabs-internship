"""
Project 1: Rule-Based AI Chatbot
Author: Ambika Rajpurohit
"""

responses = {
    "hello": "Hello! How can I help you?",
    "hi": "Hi there!",
    "how are you": "I am functioning perfectly!",
    "what is your name": "I am a Rule-Based AI Chatbot.",
    "who created you": "I was created as part of DecodeLabs AI Project 1.",
    "thanks": "You're welcome!",
    "thank you": "Glad to help!",
    "bye": "Goodbye! Have a great day!",
    "good morning": "Good morning! Hope you're having a wonderful day.",
    "good afternoon": "Good afternoon! How can I assist you?",
    "good evening": "Good evening! How can I assist you?",
    "help": "You can greet me, ask my name, or type exit to quit.",
    "what can you do": "I can respond to predefined commands and demonstrate rule-based AI.",
    "ai": "AI stands for Artificial Intelligence.",
    "python": "Python is a popular programming language used in AI and software development."
}

print("=== Rule-Based AI Chatbot ===")
print("Type 'exit' to quit.\n")

while True:

    user_input = input("You: ").lower().strip().replace("?", "")

    if user_input == "exit":
        print("Bot: Chat session ended.")
        break

    response = responses.get(
        user_input,
        "I do not understand that command."
    )

    print("Bot:", response)