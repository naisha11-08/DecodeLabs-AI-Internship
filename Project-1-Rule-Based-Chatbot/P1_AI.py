print("Rule-Based AI Chatbot")
print("Created by Naisha Jaiswal")
print("Type 'bye' to exit.\n")

#while loop executes the code repetitively and true always executes the condition, therefore, whenever user asks
#for any any question, the chatbot always executes it.
while True:

    user = input("You: ").lower().strip()
    #user is a variable holding the functionality of:
    #input: take input from the user
    #lower: makes the complete text in substring.
    #strip: removes all the extra spaces.

    if user in ["hi", "hello", "hey"]:
        print("Bot: Hello! How can I help you?")

    elif user == "how are you":
        print("Bot: I am doing great. Thanks for asking!")

    elif user == "what is your name":
        print("Bot: My name is RuleBot.")

    elif user == "who created you":
        print("Bot: I was created by Naisha.")

    elif user in ["what is ai", "ai", "what's ai", "define ai"]:
        print("Bot: AI stands for Artificial Intelligence.")

    elif user == "what can you do":
        print("Bot: I can answer simple predefined questions.")

    elif user == "which language are you written in":
        print("Bot: I am written in Python.")

    elif user == "tell me a joke":
        print("Bot: Why do programmers prefer dark mode? Because light attracts bugs!")

    elif user == "good morning":
        print("Bot: Good morning! Have a productive day.")

    elif user == "good night":
        print("Bot: Good night! Sweet dreams.")

    elif user == "thank you":
        print("Bot: You're welcome!")

    elif user == "what is your purpose":
        print("Bot: My purpose is to demonstrate rule-based AI.")

    elif user == "are you human":
        print("Bot: No, I am a chatbot.")

    elif user == "where are you from":
        print("Bot: I live inside this Python program.")

    elif user in ["bye", "exit", "quit"]:
        print("Bot: Goodbye! Have a nice day.")
        break

    else:
        print("Bot: Sorry, I don't understand that.")