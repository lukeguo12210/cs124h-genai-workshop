# CS124H GenAI Workshop: Building AI Agents

A comprehensive workshop teaching students how to build AI agents from scratch, progressing from single-agent systems to sophisticated multi-agent orchestration.

## Overview

This workshop consists of three progressive modules:

1. **Module 1**: Introduction to AI Agents (45-60 min)
2. **Module 2**: Build a Utility Agent (90-120 min)
3. **Module 3**: Multi-Agent Orchestration (120-150 min)

## Prerequisites

- **Python**: 3.9 or higher
- **API Key**: Required for all modules (see options below)
- **Basic Python knowledge**: Variables, functions, basic OOP
- **No prior AI/ML experience required**

## Getting API Access

You have two options:

### Option 1: ChatAnywhere Free API (Recommended for Students)
- **Cost**: FREE
- **Daily Limit**: 200 requests/day (perfect for workshop)
- **Setup**: Login with GitHub
- **Best For**: Students, learning, workshops

**👉 [Full ChatAnywhere Setup Guide](CHATANYWHERE_SETUP.md)**

Quick setup:
1. Get free API key: https://api.chatanywhere.tech/v1/oauth/free/render
2. Use in `.env`: `OPENAI_BASE_URL=https://api.chatanywhere.org/v1`

### Option 2: OpenAI Direct API
- **Cost**: Pay-as-you-go (~$0.0005 per request)
- **Daily Limit**: None
- **Setup**: Credit card required
- **Best For**: Production use, no limits

Get your API key: [OpenAI API Keys](https://platform.openai.com/api-keys)

## Quick Start

### 1. Clone or Download This Repository

```bash
git clone <repository-url>
cd cs124h-genai-workshop
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Set Up Environment Variables

Create a `.env` file in the project root:

```bash
cp .env.example .env
```

Edit `.env` and add your API configuration:

**For ChatAnywhere (Free):**
```
OPENAI_API_KEY=sk-your-chatanywhere-key
OPENAI_BASE_URL=https://api.chatanywhere.org/v1
OPENAI_MODEL=gpt-3.5-turbo
```

### 4. Verify Setup

**Quick test:**
```bash
python -c "from shared.config import Config; Config.validate(); print('✅ Setup successful!')"
```

**Full test (recommended):**
```bash
python test_setup.py
```

This will verify:
- ✅ Python version
- ✅ All dependencies
- ✅ API configuration
- ✅ API connection (uses 1 API request)
- ✅ Agent creation
- ✅ Tool execution

## Workshop Structure

### Module 1: Introduction to AI Agents

**Notebook:** `module1_intro.ipynb`

**What you'll learn:**
- What AI agents are and how they differ from chatbots
- Agent components: Tools, Memory, Planning
- Making OpenAI API calls
- Function calling basics

**Run it:**
```bash
jupyter notebook module1_intro.ipynb
```

---

### Module 2: Build a Utility Agent

**Notebook:** `module2_utility_agent.ipynb`

**What you'll build:**
A single-purpose agent that can:
- Read files from a directory
- List directory contents
- Search within files
- Answer questions about files

**Run it:**
```bash
jupyter notebook module2_utility_agent.ipynb
```

**Key files:**
- [`shared/agents/utility_agent.py`](shared/agents/utility_agent.py)
- [`shared/tools/file_tools.py`](shared/tools/file_tools.py)

---

### Module 3: Multi-Agent Orchestration

**Notebook:** `module3_multi_agent.ipynb`

**What you'll build:**
An orchestrator that coordinates three specialized agents:

1. **File Manager Agent**: Move, rename, delete files, create folders
2. **File Comprehender Agent**: Read files, search content, web search
3. **Duplicate Detector Agent**: Find duplicate and similar files

**Run it:**
```bash
jupyter notebook module3_multi_agent.ipynb
```

**Key files:**
- [`shared/agents/orchestrator_agent.py`](shared/agents/orchestrator_agent.py)
- [`shared/agents/file_manager_agent.py`](shared/agents/file_manager_agent.py)
- [`shared/agents/file_comprehender_agent.py`](shared/agents/file_comprehender_agent.py)
- [`shared/agents/duplicate_detector_agent.py`](shared/agents/duplicate_detector_agent.py)

---

## Web UI

Launch the interactive web interface:

```bash
cd ui
streamlit run app.py
```

The UI provides:
- **Module 2 Mode**: Chat with your Utility Agent
- **Module 3 Mode**: Chat with the Orchestrator and see sub-agent delegation

Access at: `http://localhost:8501`

## Project Structure

```
cs124h-genai-workshop/
├── README.md                          # This file
├── WORKSHOP_PLAN.md                   # Detailed implementation plan
├── .env.example                       # Environment template
├── requirements.txt                   # Python dependencies
│
├── module1_intro.ipynb                # Module 1 notebook
├── module2_utility_agent.ipynb        # Module 2 notebook
├── module3_multi_agent.ipynb          # Module 3 notebook
│
├── sample_files/                      # Test data
│   ├── documents/                     # Text files and reports
│   ├── images/                        # Image files
│   └── misc/                          # Config and data files
│
├── shared/                            # Shared code
│   ├── config.py                      # Configuration management
│   ├── agents/                        # Agent classes
│   │   ├── base_agent.py
│   │   ├── utility_agent.py
│   │   ├── orchestrator_agent.py
│   │   ├── file_manager_agent.py
│   │   ├── file_comprehender_agent.py
│   │   └── duplicate_detector_agent.py
│   ├── tools/                         # Tool implementations
│   │   ├── file_tools.py
│   │   ├── search_tools.py
│   │   └── hash_tools.py
│   └── utils/                         # Utilities
│       ├── openai_helper.py
│       └── agent_persistence.py
│
└── ui/                                # Streamlit web interface
    ├── app.py
    ├── static/
    └── README.md
```

## Key Concepts

### What is an AI Agent?

An AI agent is an AI system that can:
- **Perceive**: Understand user requests
- **Reason**: Plan steps to accomplish goals
- **Act**: Use tools to interact with the world
- **Learn**: Remember conversations

### Agent vs Chatbot

| Feature | Chatbot | Agent |
|---------|---------|-------|
| Responds to text | ✅ | ✅ |
| Uses external tools | ❌ | ✅ |
| Takes actions | ❌ | ✅ |
| Multi-step planning | ❌ | ✅ |

### Function Calling

OpenAI's function calling allows models to:
1. Recognize when a tool is needed
2. Generate the appropriate function call with arguments
3. Let you execute the function
4. Use the results in their response

## Common Tasks

### Run All Tests

```bash
# Test tool functions
python -m pytest shared/tools/ -v

# Test agents
python -m pytest shared/agents/ -v
```

### Clear Agent State

```bash
rm -rf agent_states/
```

### Reset Sample Files

```bash
git checkout sample_files/
```

### Export an Agent

```python
from shared.utils.agent_persistence import save_agent

save_agent(
    agent_name="my_agent",
    conversation_history=agent.get_conversation_history(),
    config=agent.get_config()
)
```

### Load a Saved Agent

```python
from shared.utils.agent_persistence import get_latest_agent

state = get_latest_agent("my_agent")
```

## Troubleshooting

### API Key Issues

**Error:** `OPENAI_API_KEY not found`

**Solution:**
1. Ensure `.env` file exists in project root
2. Check that `OPENAI_API_KEY=your_key` is set
3. Restart Jupyter kernel or Python session

### Import Errors

**Error:** `ModuleNotFoundError: No module named 'shared'`

**Solution:**
```python
import sys
sys.path.append('.')
```

### Rate Limiting

**Error:** `Rate limit exceeded`

**Solution:**
- Wait a moment between requests
- Use `time.sleep(1)` between API calls
- Consider upgrading OpenAI plan

### File Not Found

**Error:** `File does not exist`

**Solution:**
- Use absolute paths or relative to project root
- Check working directory: `Config.DEFAULT_WORKING_DIRECTORY`
- Verify files exist in `sample_files/`

## Extension Ideas

### For Advanced Students

1. **Add Memory System**: Implement persistent memory across sessions
2. **New Sub-Agents**: Image analyzer, code reviewer, data analyzer
3. **Real-Time Visualization**: Show agent thought process live
4. **Tool Versioning**: Allow tools to be upgraded without breaking agents
5. **Multi-User Support**: Multiple students using same system
6. **Agent Evaluation**: Metrics for measuring agent performance
7. **Local Models**: Use Ollama or other local LLMs instead of OpenAI

### Suggested Improvements

- Add more comprehensive error handling
- Implement agent memory with vector databases
- Add async/await for parallel agent execution
- Create a proper testing suite
- Add logging and monitoring
- Implement agent evaluation metrics

## Resources

### During Workshop
- [OpenAI Function Calling Guide](https://platform.openai.com/docs/guides/function-calling)
- [Microsoft AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners)
- [ChatAnywhere Setup Guide](CHATANYWHERE_SETUP.md)
- [Quick Reference Card](QUICK_REFERENCE.md)

### After Workshop
- [LangChain Documentation](https://python.langchain.com/)
- [AutoGen Framework](https://microsoft.github.io/autogen/)
- [DeepLearning.AI Courses](https://www.deeplearning.ai/)
- [Prompt Engineering Guide](https://www.promptingguide.ai/)

## Contributing

This is a workshop project for CS124H students. Feel free to:
- Report bugs
- Suggest improvements
- Add new agent examples
- Create additional modules

## License

[MIT License](LICENSE) - Feel free to use this for educational purposes.

## Support

For workshop-related questions:
- **Instructor**: Luke Guo
- **Course**: CS124H
- **Issues**: [GitHub Issues](link-to-issues)

## Acknowledgments

- Based on [Microsoft's AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners)
- Powered by OpenAI's GPT models
- Built with Streamlit, Jupyter, and Python

---

**Happy Agent Building!** 🤖
