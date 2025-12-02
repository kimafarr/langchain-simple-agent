import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

def load_api_key():
    load_dotenv()
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError("OPENAI_API_KEY not found. Set it in .env file.")
    return api_key

def create_agent():
    load_api_key()
    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0.3
    )
    return llm

def run_agent():
    agent = create_agent()
    print("🤖 Simple LangChain AI Agent")
    print("Type 'exit' to quit.\n")

    while True:
        user_input = input("Ask Kim's AI Agent Anything: ")
        if user_input.lower() in {"exit", "quit", "q"}:
            print("Agent: Goodbye! 👋")
            break

        response = agent.invoke(user_input)
        print(f"Agent: {response.content}\n")

if __name__ == "__main__":
    run_agent()