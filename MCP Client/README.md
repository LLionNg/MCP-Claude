# MCP Client Project

A Python client for interacting with Model Context Protocol (MCP) servers using Claude AI. This project allows you to connect to MCP servers and have Claude execute tools through natural language conversations.

## Features

- Connect to MCP servers via stdio transport
- Interactive chat interface with Claude AI
- Automatic tool discovery and execution
- Support for both Python and Node.js MCP servers
- Built-in web content extraction tool

## Prerequisites

- Python 3.11 or higher
- An Anthropic API key
- Node.js (if using JavaScript MCP servers)

## Installation

1. **Clone the repository** (or create the project structure):
   ```bash
   git clone <your-repo-url>
   cd mcp-client
   ```

2. **Install dependencies using uv** (recommended):
   ```bash
   uv sync
   ```

   Or using pip:
   ```bash
   pip install -r pyproject.toml
   ```

3. **Set up environment variables**:
   ```bash
   cp .env.example .env
   ```
   
   Edit `.env` and add your Anthropic API key:
   ```
   ANTHROPIC_API_KEY=your-anthropic-api-key-here
   ```

## Usage

### Running the MCP Client

The basic command structure is:
```bash
python client.py <path_to_mcp_server_script>
```

### Example: Using the Built-in Web Content Extractor

1. **Start the MCP server** (in one terminal):
   ```bash
   python mcp_server.py
   ```

2. **Connect the client** (in another terminal):
   ```bash
   python client.py mcp_server.py
   ```

3. **Interact with Claude**:
   ```
   Query: Extract the content from https://example.com
   ```

### Interactive Chat Loop

Once connected, you can have natural conversations with Claude, and it will automatically use available tools when needed:

```
MCP Client Started!
Type your queries or 'quit' to exit.

Query: What's on the homepage of anthropic.com?

[Claude will automatically use the Extract-Web-Page-Content-Tool to fetch and analyze the content]

Query: quit
```

## Project Structure

```
mcp-client/
├── client.py           # Main MCP client implementation
├── mcp_server.py       # Example MCP server with web extraction tool
├── pyproject.toml      # Project dependencies and metadata
├── uv.lock            # Locked dependency versions
├── .env.example       # Environment variable template
├── .env               # Your environment variables (not in git)
├── .gitignore         # Git ignore rules
├── .python-version    # Python version specification
└── README.md          # This file
```

## Available Tools

### Extract-Web-Page-Content-Tool

**Description**: Extracts text content from web pages

**Parameters**:
- `url` (string): The URL of the web page to extract content from

**Example usage**:
```
Query: Get me the content from https://news.ycombinator.com
Query: What are the main topics on the BBC homepage?
Query: Summarize the article at https://example.com/article
```

## Creating Custom MCP Servers

You can extend the project by creating your own MCP servers. Here's a simple example:

```python
from mcp.server.fastmcp import FastMCP

mcp = FastMCP('My Custom Server')

@mcp.tool(
    name='my-custom-tool',
    description='Description of what this tool does'
)
def my_tool(param1: str, param2: int) -> str:
    """
    Your tool implementation here.
    
    Args:
        param1: Description of parameter 1
        param2: Description of parameter 2
    
    Returns:
        str: Description of return value
    """
    return f"Result: {param1} with {param2}"

if __name__ == "__main__":
    mcp.run(transport='stdio')
```

Then run it with:
```bash
python client.py your_custom_server.py
```

## Configuration

### Environment Variables

- `ANTHROPIC_API_KEY`: Your Anthropic API key (required)

### Client Configuration

The client uses Claude Sonnet model by default. You can modify the model in `client.py`:

```python
response = self.anthropic.messages.create(
    model="claude-3-7-sonnet-20250219",  # Change this line
    max_tokens=1000,
    messages=messages,
    tools=available_tools
)
```

## Troubleshooting

### Common Issues

1. **"No module named 'mcp'" error**:
   - Make sure you've installed dependencies: `uv sync` or `pip install mcp[cli]`

2. **API key errors**:
   - Verify your `.env` file contains a valid Anthropic API key
   - Check that the `.env` file is in the project root directory

3. **Server connection issues**:
   - Ensure the MCP server script path is correct
   - Check that Python/Node.js is installed for the respective server types

4. **Tool execution failures**:
   - Check server logs for errors
   - Verify tool parameters match the expected schema

### Debug Mode

To see more detailed output, you can add debug prints to the client or run with Python's verbose mode:
```bash
python -v client.py mcp_server.py
```

## Dependencies

Key dependencies include:
- `anthropic>=0.49.0` - Anthropic API client
- `mcp[cli]>=1.6.0` - Model Context Protocol implementation
- `httpx>=0.28.1` - HTTP client for web requests
- `beautifulsoup4>=4.13.3` - HTML parsing for web content extraction

## Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

[Add your license information here]

## Support

For issues and questions:
- Check the troubleshooting section above
- Review MCP documentation: https://github.com/modelcontextprotocol
- Open an issue in this repository