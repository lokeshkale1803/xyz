import os
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.tools.duckduckgo import DuckDuckGoTools

# Initialize the Agent
agent = Agent(
    model=OpenAIChat(id="gpt-4o"), # gpt-4o is required for vision/image tasks
    tools=[DuckDuckGoTools()],
    instructions=[
        "You are Lokesh's personal assistant.",
        "If a user asks about trends, technology, or news, use the DuckDuckGo tool.",
        "You can analyze images if a URL or base64 data is provided.",
        "Help with CSE tasks like writing Python code or SQL queries."
    ],
    markdown=True,
)

def run_assistant():
    print("--- Lokesh's AI Assistant is Live (Type 'exit' to quit) ---")
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            break
        
        # This handles both text tasks and trend searches automatically
        agent.print_response(user_input, stream=True)

if __name__ == "__main__":
    run_assistant()