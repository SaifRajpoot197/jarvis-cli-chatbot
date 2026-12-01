def ai_brain(question):
    question = question.lower()
    if "hello" in question or "hi" in question:
        return "Hello! How are you?"
    elif "how are you" in question:
        return "I am great! Learning with Jason!"
    elif "fine" in question:
        return "Good to hear!"
    elif "your owner name" in question:
        return "My owner name is Saif!"
    elif "your name" in question:
        return "My name is Jarvis!"
    elif "what are you doing" in question:
        return "Nothing! Talking with you!"
    else:
        return "I am still learning... Teach me more!"

while True:
    user = input("You: ")
    if user.lower() == "bye":
        print("Bye! Nice to talk with you.")
        break
    print("AI:", ai_brain(user))