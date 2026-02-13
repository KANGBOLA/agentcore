# AgentCore

> Lightweight multi-LLM agent framework supporting Claude, OpenAI, and Ollama

AgentCore is a flexible Python framework for building AI agents with multiple LLM providers, tool integration, and conversation memory. Built for simplicity and extensibility.

## ✨ Features

- 🤖 **Multi-LLM Support** - Claude (Anthropic), OpenAI (GPT-4), and Ollama
- 🛠️ **Built-in Tools** - Web search, file operations, code execution, HTTP fetch, datetime
- 💾 **Conversation Memory** - Persistent chat history with configurable retention
- ⚙️ **YAML Configuration** - Simple bot definitions via YAML files
- 🎯 **Interactive & One-shot Modes** - CLI chat or single-prompt execution
- 🔧 **Extensible** - Easy to add custom tools and LLM providers

## 📦 Installation

```bash
# Clone the repository
git clone https://github.com/KANGBOLA/agentcore.git
cd agentcore

# Install dependencies
pip install -r requirements.txt

# Set up API keys
cp .env.example .env
# Edit .env and add your API keys
```

## 🔑 Environment Variables

Create a `.env` file in the project root:

```env
# Required for Claude-based bots
ANTHROPIC_API_KEY=sk-ant-api03-...

# Required for OpenAI-based bots
OPENAI_API_KEY=sk-...

# Optional for Ollama (local)
# OLLAMA_BASE_URL=http://localhost:11434
```

## 🚀 Quick Start

### List Available Bots

```bash
python run.py list-bots
```

### Interactive Chat

```bash
python run.py chat --bot researcher
```

### One-shot Mode

```bash
python run.py one-shot --bot translator --prompt "Translate to Korean: Hello World"
```

## 🤖 Pre-configured Bots

### Researcher
- **Provider:** Claude Sonnet 4.5
- **Tools:** Web search, HTTP fetch, datetime
- **Use case:** Search the web for information and synthesize findings

### Translator
- **Provider:** Claude Sonnet 4.5
- **Tools:** None
- **Use case:** Multilingual translation with cultural context

### Coder
- **Provider:** OpenAI GPT-4
- **Tools:** Code runner, calculator, file operations
- **Use case:** Programming assistance and code execution

## 📝 Creating Custom Bots

Create a YAML file in the `bots/` directory:

```yaml
name: my-bot
system_prompt: |
  You are a helpful assistant that...
llm:
  provider: claude  # or openai, ollama
  model: claude-sonnet-4-5-20250929
  temperature: 0.7
  max_tokens: 4096
tools: [web_search, calculator]
memory:
  max_messages: 30
  persist: true
```

## 🛠️ Available Tools

| Tool | Description |
|------|-------------|
| `web_search` | Search the web using DuckDuckGo |
| `http_fetch` | Fetch content from URLs |
| `calculator` | Perform mathematical calculations |
| `code_runner` | Execute Python code safely |
| `file_ops` | Read and write files |
| `datetime` | Get current date and time |

## 🏗️ Architecture

```
agentcore/
├── bots/              # Bot configuration files (YAML)
├── core/              # Core engine and configuration
│   ├── config.py      # Bot config loading
│   ├── engine.py      # Main conversation engine
│   └── memory.py      # Conversation history
├── llm/               # LLM provider implementations
│   ├── claude.py      # Anthropic Claude
│   ├── openai_llm.py  # OpenAI GPT
│   ├── ollama_llm.py  # Ollama local models
│   └── router.py      # Provider selection
├── tools/             # Tool implementations
│   ├── base.py        # Tool base class
│   ├── web_search.py  # DuckDuckGo search
│   ├── calculator.py  # Math operations
│   └── ...
├── interfaces/        # User interfaces
│   └── cli.py         # Command-line interface
└── run.py             # Main entry point
```

## 🔧 Adding Custom Tools

1. Create a new file in `tools/` directory:

```python
from tools.base import Tool

class MyTool(Tool):
    name = "my_tool"
    description = "Description of what this tool does"
    parameters = {
        "param1": {
            "type": "string",
            "description": "Parameter description",
            "required": True,
        }
    }

    def execute(self, param1: str = "", **kwargs) -> str:
        # Your tool logic here
        return f"Result: {param1}"

TOOL = MyTool()
```

2. Register in `tools/base.py`:

```python
TOOL_MODULES = {
    # ...
    "my_tool": "tools.my_tool",
}
```

3. Use in bot configuration:

```yaml
tools: [my_tool]
```

## 📚 Usage Examples

### Research Assistant

```bash
python run.py chat --bot researcher
```

```
You: What are the latest developments in AI?
Bot: Let me search for that information...
[Uses web_search tool to find recent AI news]
Bot: Based on recent sources, here are the key developments...
```

### Code Helper

```bash
python run.py one-shot --bot coder --prompt "Write a Python function to check if a number is prime"
```

### Multilingual Translation

```bash
python run.py one-shot --bot translator --prompt "Translate to Spanish: Good morning, how are you?"
```

## 🎯 Features in Detail

### Conversation Memory

- Automatic conversation history tracking
- Configurable message retention (`max_messages`)
- Optional persistence to JSON files
- Context management for long conversations

### Tool Integration

- Automatic tool schema generation
- JSON Schema 2020-12 compliant
- Support for both Anthropic and OpenAI tool formats
- Error handling and validation

### Multi-LLM Support

- **Claude (Anthropic):** Best for reasoning, research, and nuanced tasks
- **OpenAI (GPT-4):** Strong general-purpose capabilities
- **Ollama:** Run models locally for privacy and cost savings

## 🐛 Troubleshooting

### API Key Errors

```bash
Error: ANTHROPIC_API_KEY not set in .env
```

**Solution:** Create a `.env` file with your API key

### Import Errors

```bash
ModuleNotFoundError: No module named 'anthropic'
```

**Solution:** Install dependencies: `pip install -r requirements.txt`

### Tool Schema Errors

```bash
Error: JSON schema is invalid
```

**Solution:** This has been fixed in the latest version. Update to the latest commit.

## 🤝 Contributing

Contributions are welcome! Areas for improvement:

- Additional tool implementations
- New LLM provider integrations
- Enhanced conversation UI
- Unit tests and documentation
- Performance optimizations

## 📄 License

MIT License - feel free to use in your own projects!

## 🔗 Links

- **Repository:** https://github.com/KANGBOLA/agentcore
- **Issues:** https://github.com/KANGBOLA/agentcore/issues

## 🙏 Credits

Built with:
- [Anthropic Claude API](https://www.anthropic.com/)
- [OpenAI API](https://openai.com/)
- [Typer](https://typer.tiangolo.com/) - CLI framework
- [Rich](https://rich.readthedocs.io/) - Terminal formatting

---

**Made with ❤️ using Claude Sonnet 4.5**
