# 🤖 Jarvis - Simple Rule-Based CLI Chatbot

A lightweight, beginner-friendly command-line AI chatbot built in Python. Jarvis responds to basic greetings and conversational questions using simple keyword matching.

## ✨ Features

* **Interactive Chat Loop:** Continuously chats with the user in the terminal until `bye` is entered.
* **Case-Insensitive Matching:** Understands inputs regardless of uppercase or lowercase letters.
* **Custom Persona:** Introduces itself as **Jarvis** and recognizes its creator (**Saif**).
* **Zero External Libraries:** Runs purely on standard Python without requiring any third-party installations.

## 🚀 Getting Started

### Prerequisites
* Python 3.x installed on your system.

### Installation & Usage
1. Clone the repository or download the script:
   ```bash
   git clone https://github.com
   cd jarvis-cli-chatbot
   ```
2. Run the script in your terminal:
   ```bash
   python jarvis.py
   ```
3. Start typing your messages. Type `bye` to end the conversation.

## 💬 Supported Prompts

| User Input Keywords | Jarvis Response |
| :--- | :--- |
| `hello`, `hi` | Hello! How are you? |
| `how are you` | I am great! Learning with Jason! |
| `fine` | Good to hear! |
| `your name` | My name is Jarvis! |
| `your owner name` | My owner name is Saif! |
| `what are you doing` | Nothing! Talking with you! |
| *Anything else* | I am still learning... Teach me more! |

## 💡 Example Output

```text
You: Hi
AI: Hello! How are you?
You: What is your name?
AI: My name is Jarvis!
You: Who is your owner name?
AI: My owner name is Saif!
You: Tell me a joke
AI: I am still learning... Teach me more!
You: bye
Bye! Nice to talk with you.
```

## 👤 Author
* **Saif**
