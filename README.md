# ⚓ NavalCode

> AI-powered code intelligence for your terminal.

NavalCode is a command-line tool that lets developers interact with their codebase using natural language. It combines a Java CLI, a Python analysis engine, and a local Large Language Model (Ollama) to explain projects, search source code, and answer questions about software.

---

## 🚀 Why NavalCode?

Instead of manually searching through hundreds of files, simply ask questions like:

```bash
naval "What does this project do?"

naval "Explain scanner.py"

naval "How does authentication work?"
```

NavalCode scans the project, gathers relevant source code, and uses a local AI model to generate explanations directly in the terminal.

---

## ✨ Current Features

- 🤖 AI-powered project explanation
- 🔍 Keyword search across Python and Java files
- 💻 Java command-line interface
- 🐍 Python code analysis engine
- 🧠 Local AI using Ollama (Phi-3)
- ⚡ Works entirely offline

---

## 🏗 Architecture

```
                 User
                   │
                   ▼
            Java CLI (NavalCLI)
                   │
          ProcessBuilder IPC
                   │
                   ▼
          Python AI Engine
          ├── scanner.py
          ├── search.py
          └── ai_engine.py
                   │
                   ▼
           Ollama (Phi-3)
                   │
                   ▼
          AI-generated Response
```

---

## 🛠 Tech Stack

| Technology | Purpose |
|------------|---------|
| Java | Command-line interface |
| Python | Code analysis engine |
| Ollama | Local LLM integration |
| Phi-3 | AI model |

---

## 📂 Project Structure

```
NavalCode/

├── java/
│   └── NavalCLI.java
│
├── python/
│   ├── ai_engine.py
│   ├── scanner.py
│   └── search.py
│
└── README.md
```

---

## ⚡ Example Commands

Explain the project

```bash
java -cp java NavalCLI "Explain this project"
```

Search for a keyword

```bash
java -cp java NavalCLI find scanner
```

Ask a question

```bash
java -cp java NavalCLI "How does the scanner work?"
```

---

## 📈 Roadmap

### ✅ Version 0.1

- Java CLI
- Python AI Engine
- Ollama Integration
- Project Scanner
- Keyword Search

### 🚧 Version 0.2

- Explain individual files
- `.navalignore`
- Improved prompt engineering
- Better command handling

### 🔮 Future

- Semantic code search
- Security analysis
- FastAPI backend
- Project indexing
- HUESC integration

---

## 🎯 Purpose

NavalCode is a portfolio project exploring the intersection of:

- Artificial Intelligence
- Software Engineering
- Developer Tooling
- Command-Line Interfaces
- Local Large Language Models

The long-term vision is to evolve NavalCode into a modular code intelligence engine that integrates with the HUESC AI ecosystem.

---

## 📜 License

MIT License
