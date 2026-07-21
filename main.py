from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langchain.tools import tool
from langgraph.prebuilt import create_react_agent
from dotenv import load_dotenv

load_dotenv()

@tool
def calculator(a: float, b: float) -> str:
    """Add two numbers together."""
    print("Calculator tool has been called.")
    result = a + b
    return f"The sum of {a} and {b} is {result}"

@tool
def say_hello(name: str) -> str:
    """Greet a person by name."""
    print("Greeting tool has been called.")
    return f"Hello {name}, I hope you are well today."

def main():
    model = ChatOpenAI(
    model="gpt-4.1-mini",
    temperature=0
    )

    tools = [calculator, say_hello]
    # Create an agent from a model and a list of tools
    agent = create_react_agent(model, tools)

    print("Welcome! I'm your AI assistant.")
    print("Type 'quit' to exit.")

    while True:
        user_input = input("\nYou: ").strip()

        # Do not process if the user enters nothing
        if not user_input:
            continue

        # quit, Quit, QUIT...
        if user_input.lower() == "quit":
            print("Goodbye!")
            break

        print("\nAssistant: ", end="")

        try:
            for chunk in agent.stream(
                {
                    "messages": [
                        HumanMessage(content=user_input)
                    ]
                }
            ):
                if "agent" in chunk:
                    messages = chunk["agent"].get("messages", [])

                    for message in messages:
                        print(message.content, end="")

            print()

        except Exception as error:
            print(f"\nAn error occurred: {error}")


if __name__ == "__main__":
    main()