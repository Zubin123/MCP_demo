"""Simple chat mcp with built in memory.

This example demonstrates how to build mcp agent with its buil-in 
conversation history capabilities for better contextual interactions"""

import asyncio
from dotenv import load_dotenv
from langchain_groq.chat_models import ChatGroq
from mcp_use.client.client import MCPClient
from mcp_use.agents.mcpagent import MCPAgent
import os

async def run_memory_chat():
    """run a chat using MCPAgents built-in conversation memory
    """
    load_dotenv()
    os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")

    config_file = "browser_mcp.json"

    print("Initializing chat...")

    #Create mcp client and agent with memory enabled
    client  = MCPClient.from_config_file(config_file)
    llm = ChatGroq(model="llama-3.3-70b-versatile")

    agent = MCPAgent(
        llm = llm,
        client = client,
        max_steps = 15,
        memory_enabled = True, #enable built-in conversation history        
    )

    print("\n====Interactive MCP Chat =====")
    print("Type 'exit' to end the chat.")
    print("Type 'clear' to clear the conversation memory.")
    print("================================\n")

    try:
        #main chat loop
        while True:
            #get user input
            user_input = input("\nYou: ")
            
            #check for exit commands
            if user_input.lower() in ["exit", "quit", "bye"]:
                print("Ending conversation...")
                break

            #check for clear history command
            if user_input.lower() == "clear":
                agent.clear_conversation_history()
                print("Conversation memory cleared.")
                continue

            #get response from agent
            print("\nAssistant:",end="",flush=True)

            try:
                #run the agent with user input(memory handling is automatic)
                response = await agent.run(user_input)
                print(response)
            except Exception as e:
                print(f"\nError: {e}")
                
    finally:
        #clean up
        if client and client.sessions:
            await client.close_all_sessions()

if __name__ == "__main__":
    asyncio.run(run_memory_chat())
