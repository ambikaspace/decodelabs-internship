# Rule-Based AI Chatbot

## Project Overview

This project is a Rule-Based AI Chatbot developed using Python as part of DecodeLabs Artificial Intelligence Project 1.

The chatbot responds to predefined user inputs using decision-making logic and remains active through a continuous loop until the user enters an exit command.

---

## Objective

To understand the fundamentals of Artificial Intelligence through deterministic rule-based systems and implement a chatbot using control flow and logic.

---

## Features

* Handles greeting messages
* Responds to predefined questions
* Accepts exit commands
* Uses input sanitization
* Uses dictionary-based response mapping
* Provides fallback responses for unknown inputs
* Runs continuously using a while loop

---

## Technologies Used

* Python 3
* Visual Studio Code

---

## AI Concepts Implemented

### Input Sanitization

User input is normalized using:

```python
.lower().strip().replace("?", "")
```

### Control Flow

The chatbot uses a continuous loop to stay active until an exit command is received.

### Dictionary Lookup

Responses are stored in a dictionary and retrieved using:

```python
responses.get(user_input, "I do not understand that command.")
```

### Deterministic AI

The chatbot produces predictable outputs based on predefined rules.

---

## IPO Model

Input → User enters a message

Process → Input is sanitized and matched with predefined rules

Output → Chatbot displays the appropriate response

---

## How to Run

1. Open terminal
2. Navigate to the project folder
3. Run:

```bash
python chatbot.py
```

4. Start chatting with the bot
5. Type `exit` to end the conversation

---

## Sample Interaction

You: hello

Bot: Hello! How can I help you?

You: what is your name

Bot: I am a Rule-Based AI Chatbot.

You: exit

Bot: Chat session ended.

---

## Author

Ambika Rajpurohit
DecodeLabs AI Internship Program
