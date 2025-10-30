# Workshop Quick Reference Card

## API Setup

### ChatAnywhere (Free - Recommended)
```bash
# In .env file:
OPENAI_API_KEY=sk-your-chatanywhere-key
OPENAI_BASE_URL=https://api.chatanywhere.org/v1
OPENAI_MODEL=gpt-3.5-turbo
```

**Get key**: https://api.chatanywhere.tech/v1/oauth/free/render
**Limit**: 200 requests/day

### OpenAI Direct
```bash
# In .env file:
OPENAI_API_KEY=sk-your-openai-key
OPENAI_MODEL=gpt-3.5-turbo
```

**Get key**: https://platform.openai.com/api-keys
**Cost**: ~$0.0005 per request

---

## Module 1: Basics

### Simple API Call
```python
from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[{"role": "user", "content": "Hello!"}]
)
print(response.choices[0].message.content)
```

### Function Calling Schema
```python
tools = [{
    "type": "function",
    "function": {
        "name": "function_name",
        "description": "What it does",
        "parameters": {
            "type": "object",
            "properties": {
                "param1": {"type": "string", "description": "..."},
                "param2": {"type": "number", "description": "..."}
            },
            "required": ["param1"]
        }
    }
}]
```

---

## Module 2: Utility Agent

### Create Agent
```python
from shared.agents.utility_agent import create_utility_agent

agent = create_utility_agent(working_directory="./sample_files")
```

### Available Tools
- `list_directory(path)` - List files
- `read_file(path)` - Read file contents
- `search_in_file(path, query)` - Search in file
- `get_file_metadata(path)` - Get file info

### Chat with Agent
```python
response = agent.chat("What files are in the documents folder?")
print(response)
```

### Direct Tool Use (No API call)
```python
result = agent.list_files("./sample_files")
print(result)
```

### Export Agent
```python
from shared.utils.agent_persistence import save_agent

save_agent(
    agent_name="my_agent",
    conversation_history=agent.get_conversation_history(),
    config=agent.get_config()
)
```

---

## Module 3: Multi-Agent System

### Create Orchestrator
```python
from shared.agents.orchestrator_agent import create_orchestrator_agent

orchestrator = create_orchestrator_agent("./sample_files")
```

### Sub-Agents

**File Manager** - File operations
- `move_file(source, destination)`
- `rename_file(path, new_name)`
- `delete_file(path, confirm=True)`
- `create_folder(path)`

**File Comprehender** - Reading & searching
- `read_file(path)`
- `search_in_file(path, query)`
- `web_search(query)`
- `search_files_by_content(directory, query)`

**Duplicate Detector** - Finding duplicates
- `calculate_file_hash(path)`
- `compare_files(path1, path2)`
- `find_duplicates_in_folder(directory)`
- `calculate_similarity_score(path1, path2)`

### Complex Tasks
```python
task = """
Find all duplicate files, read one pair,
and suggest which to delete.
"""
response = orchestrator.chat(task)
```

---

## Common Commands

### Run Notebook
```bash
jupyter notebook module1_intro.ipynb
```

### Launch UI
```bash
cd ui
streamlit run app.py
```

### Verify Setup
```bash
python -c "from shared.config import Config; Config.validate(); print('✅ OK')"
```

### Check API Usage
Look at terminal output for:
- `[Function Call]` - Tool being used
- `[Function Result]` - Tool output
- `[Orchestrator → SubAgent]` - Delegation

---

## Troubleshooting

### Rate Limit Hit
```python
# Wait and retry, or optimize requests:
# 1. Test tools directly (no API)
result = agent.execute_tool("list_directory", path="./sample_files")

# 2. Reduce max_tokens in .env
MAX_TOKENS=500
```

### Import Error
```python
# Add to notebook cell:
import sys
sys.path.append('.')
```

### File Not Found
```python
# Use absolute paths:
import os
full_path = os.path.abspath("sample_files/documents/report1.txt")
```

---

## Conservation Tips

### Minimize API Calls

❌ **Don't do this:**
```python
# Each chat uses 1+ API calls
agent.chat("List files")
agent.chat("Read file1")
agent.chat("Read file2")
```

✅ **Do this instead:**
```python
# Single request with full task
agent.chat("List files, then read file1 and file2")
```

### Test Locally First
```python
# Test tools without AI (0 API calls)
from shared.tools.file_tools import list_directory
result = list_directory("./sample_files")

# Then use agent for complex tasks
agent.chat("Analyze all the files")
```

---

## Useful Snippets

### View Conversation History
```python
history = agent.get_conversation_history()
for msg in history:
    print(f"{msg['role']}: {msg['content'][:50]}...")
```

### Clear History
```python
agent.clear_history()
```

### Check Sub-Agent Activity
```python
for name, sub_agent in orchestrator.get_sub_agents().items():
    count = len(sub_agent.get_conversation_history())
    print(f"{name}: {count} messages")
```

### Interactive Loop
```python
while True:
    user_input = input("You: ")
    if user_input.lower() == 'quit':
        break
    response = agent.chat(user_input)
    print(f"Agent: {response}")
```

---

## Example Queries

### Module 2 Examples
```
"What files are in the sample_files directory?"
"Read report1.txt and summarize it"
"Search for 'Important' in all documents"
"What's the size of notes.md?"
```

### Module 3 Examples
```
"Find all duplicate files in sample_files"
"Read all reports and create a summary"
"Organize files by type into folders"
"Find duplicates and delete the older versions"
```

---

## Resource Links

- **Workshop Docs**: [README.md](README.md)
- **ChatAnywhere Setup**: [CHATANYWHERE_SETUP.md](CHATANYWHERE_SETUP.md)
- **Detailed Plan**: [WORKSHOP_PLAN.md](WORKSHOP_PLAN.md)
- **OpenAI Docs**: https://platform.openai.com/docs
- **Function Calling**: https://platform.openai.com/docs/guides/function-calling

---

**Print this page and keep it handy during the workshop!**
