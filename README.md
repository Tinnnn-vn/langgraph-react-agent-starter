# LangGraph ReAct Agent Starter

A beginner-friendly command-line AI assistant built with Python, LangGraph, LangChain, and OpenAI.

The assistant can understand user requests, decide whether it needs to use a tool, call the appropriate Python function, and return the result to the user.

## Features

- Chat with an OpenAI language model from the terminal
- Add two numbers using a custom calculator tool
- Greet a person using a custom greeting tool
- Automatically select the appropriate tool
- Stream the assistant's response
- Exit the program by typing `quit`
- Load the OpenAI API key securely from a `.env` file

## How It Works

The application creates a ReAct Agent with access to two Python tools:

1. `calculator` — adds two numbers
2. `say_hello` — greets a person by name

When the user enters a message, the Agent analyzes the request and decides what to do.

```text
User message
     |
     v
OpenAI model analyzes the request
     |
     v
Does the Agent need a tool?
     |
     +------ No ------> Answer directly
     |
     +------ Yes -----> Call a Python tool
                            |
                            v
                       Receive the result
                            |
                            v
                       Answer the user
```

## Project Structure

```text
langgraph-react-agent-starter/
│
├── main.py
├── README.md
├── requirements.txt
├── .gitignore
└── .env
```

The `.env` file contains private information and must not be uploaded to GitHub.

## Requirements

Before running the project, make sure you have:

- Python installed
- Git installed
- An OpenAI API key
- A GitHub account

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/langgraph-react-agent-starter.git
```

Replace `YOUR_USERNAME` with your GitHub username.

Move into the project directory:

```bash
cd langgraph-react-agent-starter
```

### 2. Create a virtual environment

On Windows:

```bash
python -m venv .venv
```

Activate it with PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Or activate it with Command Prompt:

```cmd
.venv\Scripts\activate
```

On macOS or Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install the dependencies

```bash
pip install -r requirements.txt
```

The `requirements.txt` file should contain:

```text
langchain
langchain-core
langchain-openai
langgraph
python-dotenv
```

### 4. Create a `.env` file

Create a file named `.env` in the project directory:

```env
OPENAI_API_KEY=your_openai_api_key_here
```

Replace `your_openai_api_key_here` with your actual OpenAI API key.

Do not share your API key or upload the `.env` file to GitHub.

## Running the Application

Run the program with:

```bash
python main.py
```

You should see:

```text
Welcome! I'm your AI assistant. Type 'quit' to exit.
You can ask me to perform calculations or chat with me.
```

## Example Usage

### Calculator tool

```text
You: Add 15 and 25

Tool has been called.
Assistant: The sum of 15.0 and 25.0 is 40.0
```

### Greeting tool

```text
You: Say hello to Nam

Tool has been called.
Assistant: Hello Nam, I hope you are well today
```

### Normal conversation

```text
You: What is Python?

Assistant: Python is a popular programming language that is known for its simple and readable syntax.
```

### Exit the application

```text
You: quit
```

## Main Technologies

- Python
- LangChain
- LangGraph
- OpenAI
- python-dotenv

## Learning Goals

This project demonstrates how to:

- Connect a Python application to an OpenAI model
- Create custom tools using the `@tool` decorator
- Build a ReAct Agent with LangGraph
- Send user messages to an AI Agent
- Stream Agent responses
- Store API keys safely with environment variables
- Build a command-line chat loop

## Security

Never upload your `.env` file or OpenAI API key to GitHub.

Make sure your `.gitignore` file contains:

```gitignore
.env
.venv/
venv/
__pycache__/
*.pyc
.vscode/
.idea/
```

If an API key is accidentally uploaded, remove it from the repository and replace the key immediately.

## Future Improvements

Possible improvements for this project include:

- Support subtraction, multiplication, and division
- Add conversation memory
- Add a weather tool
- Add a web search tool
- Handle API and network errors
- Create a graphical user interface
- Save conversations to a file or database
- Add unit tests

## License

This project can be used for learning and educational purposes.

You may add an MIT License if you want other people to freely use, modify, and share the project.
