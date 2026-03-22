# NavalCode 🚀

NavalCode is an AI-powered command-line tool that analyzes a codebase and allows developers to interact with their project using natural language.

## ✨ Features

- Ask questions about your project
- Search for keywords across code files
- Explain code using AI (Ollama)

## 🛠 Tech Stack

- Java (CLI interface)
- Python (AI engine)
- Ollama (Local LLM)

## ⚡ How It Works

1. Java CLI receives user input
2. Calls Python backend
3. Python scans project files
4. Sends context to Ollama
5. AI generates response
6. Output displayed in terminal

## 📦 Usage

```bash
java -cp java NavalCLI "Explain this project"
java -cp java NavalCLI find main
