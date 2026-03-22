import sys
import ollama
from scanner import scan_project
from search import find_keyword

if len(sys.argv) < 2:
    print("No command provided.")
    sys.exit()

command = sys.argv[1]

# FIND COMMAND
if command == "find":

    if len(sys.argv) < 3:
        print("Please provide a keyword.")
        sys.exit()

    keyword = sys.argv[2]

    results = find_keyword(".", keyword)

    print("\nFound in:\n")

    for r in results:
        print(r)

    sys.exit()


# AI MODE
question = command

code = scan_project(".")

prompt = f"""
You are a senior software engineer.

Explain the following project.

Code:
{code}

Question:
{question}
"""

response = ollama.chat(
    model="phi3",
    messages=[{"role": "user", "content": prompt}]
)

print(response["message"]["content"])