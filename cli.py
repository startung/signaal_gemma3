import os
from pathlib import Path

from dotenv import load_dotenv

from gemma3_app import Gemma3App

load_dotenv()

app = Gemma3App(data_dir=Path("."), ollama_host=os.getenv("OLLAMA_HOST", "http://localhost:11434"))

print("signaal-gemma3 interactive mode")
print("Type 'help' for commands, 'quit' to exit.\n")

while True:
    try:
        user_input = input("> ")
    except (KeyboardInterrupt, EOFError):
        print("\nBye!")
        break
    if user_input.strip().lower() == "quit":
        print("Bye!")
        break
    for line in app.handle(user_input, sender="+447123456789"):
        print(line)
