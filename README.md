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
