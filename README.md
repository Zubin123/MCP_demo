# MCP Demo - Interactive Chat with Memory

An interactive chat application built using the Model Context Protocol (MCP) with built-in conversation memory capabilities. This project demonstrates how to create an MCP agent that maintains conversation history for contextual interactions.

## Overview

This project implements an MCP (Model Context Protocol) agent that enables interactive conversations with memory management. The agent uses Groq's LLM (Llama 3.3 70B Versatile) and is configured to work with multiple MCP servers including Playwright (for browser automation) and Airbnb (for listing searches).

## Features

- 🤖 **MCP Agent with Memory**: Built-in conversation history management for contextual interactions
- 💬 **Interactive Chat Interface**: Simple command-line interface for real-time conversations
- 🔧 **Multiple MCP Servers**: Configured with Playwright and Airbnb MCP servers
- 🧠 **Conversation Memory**: Automatic handling of conversation context across interactions
- 🎯 **Error Handling**: Robust error handling and cleanup mechanisms

## Prerequisites

- Python 3.11 or higher
- Node.js and npm (for MCP servers that require npx)
- Groq API key

## Installation

1. **Clone or navigate to the project directory:**
   ```bash
   cd mcp_demo
   ```

2. **Install dependencies using uv (recommended):**
   ```bash
   uv sync
   ```

   Or if using pip:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables:**
   Create a `.env` file in the project root with your Groq API key:
   ```
   GROQ_API_KEY=your_groq_api_key_here
   ```

## Configuration

The project uses `browser_mcp.json` to configure MCP servers. Currently configured servers:

- **Playwright**: Browser automation server (`@playwright/mcp`)
- **Airbnb**: Airbnb listing search server (`@openbnb/mcp-server-airbnb`)

You can modify `browser_mcp.json` to add or remove MCP servers as needed.

## Usage

1. **Run the application:**
   ```bash
   python main.py
   ```

2. **Interactive Commands:**
   - Type your message to start a conversation
   - Type `clear` to clear the conversation memory
   - Type `exit`, `quit`, or `bye` to end the chat

3. **Example Session:**
   ```
   =====Interactive MCP Chat =====
   Type 'exit' to end the chat.
   Type 'clear' to clear the conversation memory.
   ================================

   You: Hello, can you help me find an Airbnb in New York?
   Assistant: [Agent response with MCP server interaction]

   You: What about availability next week?
   Assistant: [Response with conversation context maintained]
   ```

## Project Structure

```
mcp_demo/
├── main.py              # Main application entry point
├── browser_mcp.json     # MCP server configuration
├── pyproject.toml       # Project dependencies and metadata
├── uv.lock              # Dependency lock file
└── README.md            # Project documentation
```

## Code Overview

### main.py

The main application file that:
- Initializes the MCP client from configuration
- Creates an MCPAgent with memory enabled
- Implements the interactive chat loop
- Handles user commands (exit, clear)
- Manages cleanup of MCP sessions

**Key Components:**
- `run_memory_chat()`: Main async function that runs the interactive chat
- Uses `MCPClient.from_config_file()` to load server configuration
- Creates `MCPAgent` with `memory_enabled=True` for conversation history
- Handles async operations with `asyncio.run()`

### browser_mcp.json

Configuration file defining MCP servers:
- Playwright MCP server for browser automation
- Airbnb MCP server for listing searches

## Dependencies

- **asyncio** (>=4.0.0): Async/await support
- **dotenv** (>=0.9.9): Environment variable management
- **langchain-groq** (>=1.1.1): Groq LLM integration
- **langchain-openai** (>=1.1.7): LangChain OpenAI integration
- **mcp-use** (>=1.5.2): MCP client and agent framework

## MCP Agent Configuration

The agent is configured with:
- **LLM**: Groq's `llama-3.3-70b-versatile` model
- **Max Steps**: 15 (maximum reasoning steps per query)
- **Memory Enabled**: True (maintains conversation history)

## Error Handling

The application includes:
- Try-except blocks for agent execution errors
- Cleanup of MCP client sessions on exit
- Graceful handling of user input errors

## Troubleshooting

1. **API Key Issues:**
   - Ensure your `.env` file contains a valid `GROQ_API_KEY`
   - Verify the API key is set correctly in the environment

2. **MCP Server Connection:**
   - Ensure Node.js and npm are installed for servers that use `npx`
   - Check that MCP server packages are accessible

3. **Memory Issues:**
   - Use the `clear` command to reset conversation history if needed
   - Memory is managed automatically by the MCPAgent

## License

[Add your license information here]

## Contributing

[Add contributing guidelines if applicable]

## Acknowledgments

- Built using the MCP (Model Context Protocol) framework
- Powered by Groq's LLM API
- Uses LangChain for LLM integration
