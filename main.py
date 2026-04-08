from actions.system_control import open_app
from actions.file_manager import search_file
from actions.browser import open_website, search_google
from core.intent_parser import parse_command

print("OMNIX V1 Initialized...")

while True:
    command = input("You: ")

    if command.lower() in ["exit", "quit"]:
        print("OMNIX: Shutting down.")
        break

    intent, value = parse_command(command)

    if intent == "open_app":
        result = open_app(value)

    elif intent == "search_file":
        result = search_file(value)

    elif intent == "open_website":
        result = open_website(value)

    elif intent == "search_google":
        result = search_google(value)

    else:
        result = "I didn't understand that."

    print(f"OMNIX: {result}")