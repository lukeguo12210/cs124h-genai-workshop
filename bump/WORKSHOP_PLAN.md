# CS124H GenAI Workshop - Implementation Plan

## Workshop Overview

This workshop teaches students to build AI agents from scratch, progressing from basic single agents to sophisticated multi-agent systems. Based on Microsoft's "AI Agents for Beginners" curriculum.

## Target Audience
- Students using Android Studio (but notebooks run in browser/Colab)
- Basic Python knowledge assumed
- No prior AI/ML experience required

## Tech Stack
- **Language**: Python 3.9+
- **LLM API**: OpenAI (GPT-4 or GPT-3.5-turbo)
- **UI Framework**: Streamlit (simple, fast, Python-native)
- **Environment**: Jupyter Notebooks + Streamlit web interface
- **Dependencies**: openai, streamlit, python-dotenv, hashlib, pathlib

---

## Module Structure

### Module 1: Introduction to AI Agents (45-60 min)
**Learning Objectives:**
- Understand what an AI agent is vs. a simple chatbot
- Learn about agent components: Tools, Memory, Planning
- Explore real-world agent applications
- Understand the tech stack (OpenAI API, function calling)

**Content:**
- Conceptual introduction with examples
- Simple API call demonstration
- Introduction to function calling
- Setting up environment (.env file, API keys)

**Deliverables:**
- `module1_intro.ipynb` - Interactive notebook with theory and basic examples
- Students make their first OpenAI API call
- Students understand how function calling works

---

### Module 2: Build a Utility Agent (90-120 min)
**Learning Objectives:**
- Build a single-purpose agent with file reading capabilities
- Implement tools (functions) for the agent
- Handle agent-user conversations
- Export agent for reuse in Module 3

**Agent Capabilities:**
- Read files from specified directory (default: sample_files/)
- List directory contents
- Search file contents
- Answer questions about files
- Maintain conversation history

**Content:**
- Tool definition and implementation
- OpenAI function calling in practice
- Agent class design pattern
- Conversation loop implementation
- Agent state management and persistence

**Deliverables:**
- `module2_utility_agent.ipynb` - Full implementation
- `shared/agents/utility_agent.py` - Agent class
- `shared/tools/file_tools.py` - File reading tools
- Students can chat with their agent about files
- Agent configuration saved for Module 3

---

### Module 3: Multi-Agent Orchestration (120-150 min)
**Learning Objectives:**
- Understand multi-agent architecture
- Implement specialized agents with distinct tools
- Build an orchestrator that delegates tasks
- Handle inter-agent communication

**Architecture:**
```
User <-> Orchestrator Agent (Planning + Delegation)
              |
              +-> File Manager Agent (move, rename, delete)
              +-> File Comprehender Agent (read, search, web search)
              +-> Duplicate Detector Agent (hash, compare, find duplicates)
```

**Orchestrator Changes:**
- Module 2 agent LOSES direct file reading
- GAINS ability to delegate to sub-agents
- Responsible for: Planning, thinking, user communication, task decomposition

**Content:**
- Agent specialization patterns
- Tool routing and delegation
- Multi-agent communication protocols
- Error handling across agents
- Complex workflow orchestration

**Deliverables:**
- `module3_multi_agent.ipynb` - Full multi-agent system
- `shared/agents/orchestrator_agent.py` - Orchestrator
- `shared/agents/file_manager_agent.py` - File operations agent
- `shared/agents/file_comprehender_agent.py` - File reading agent
- `shared/agents/duplicate_detector_agent.py` - Duplicate detection agent
- Students can run complex multi-step file operations

---

## UI Application Structure

### Single-Page Interface (`ui/app.py`)
**Purpose:** Unified interface that adapts based on current module

**Features:**
1. **Module Selector**: Dropdown or tabs (Module 2 | Module 3)
2. **Module 2 Mode**:
   - Simple chatbox
   - User talks directly to utility agent
   - Shows agent's file reading actions
3. **Module 3 Mode**:
   - Enhanced chatbox
   - User talks to orchestrator
   - Shows orchestrator's planning
   - Displays sub-agent delegation and results
   - Visual agent communication flow

**Tech Stack:** Streamlit
- Easy to build
- Python-native (no JS needed)
- Great for prototypes
- Built-in chat components

---

## File Structure

```
cs124h-genai-workshop/
├── .env.example                    # Template for API keys
├── .gitignore                      # Ignore .env, __pycache__, etc.
├── requirements.txt                # Python dependencies
├── README.md                       # Setup instructions
├── WORKSHOP_PLAN.md               # This file
│
├── sample_files/                   # Test data for students
│   ├── documents/
│   │   ├── report1.txt
│   │   ├── report2.txt
│   │   ├── notes.md
│   │   └── duplicate_report1.txt  # Duplicate for testing
│   ├── images/
│   │   ├── photo1.jpg
│   │   └── photo1_copy.jpg        # Duplicate for testing
│   └── misc/
│       ├── data.json
│       └── config.yaml
│
├── module1_intro.ipynb             # Module 1: Concepts & Setup
├── module2_utility_agent.ipynb     # Module 2: Single Agent
├── module3_multi_agent.ipynb       # Module 3: Multi-Agent System
│
├── ui/
│   ├── app.py                      # Streamlit app (single page, module switching)
│   ├── requirements.txt            # UI-specific requirements
│   └── static/
│       └── style.css               # Optional custom styling
│
└── shared/                         # Shared code across modules
    ├── __init__.py
    ├── config.py                   # Config management, module state
    │
    ├── agents/
    │   ├── __init__.py
    │   ├── base_agent.py           # Base class for all agents
    │   ├── utility_agent.py        # Module 2 agent
    │   ├── orchestrator_agent.py   # Module 3 orchestrator
    │   ├── file_manager_agent.py   # Sub-agent 1
    │   ├── file_comprehender_agent.py  # Sub-agent 2
    │   └── duplicate_detector_agent.py  # Sub-agent 3
    │
    ├── tools/
    │   ├── __init__.py
    │   ├── file_tools.py           # File operations (read, move, rename, delete)
    │   ├── search_tools.py         # Web search, content search
    │   └── hash_tools.py           # File hashing, duplicate detection
    │
    └── utils/
        ├── __init__.py
        ├── openai_helper.py        # OpenAI API wrapper
        └── agent_persistence.py    # Save/load agent state
```

---

## Implementation TODO List

### Phase 1: Core Infrastructure ✓ (Completed)
- [x] Create directory structure
- [ ] Create `.env.example` with OpenAI API key template
- [ ] Create `requirements.txt` with all dependencies
- [ ] Create `.gitignore`
- [ ] Create `shared/__init__.py` files

### Phase 2: Shared Utilities
- [ ] Implement `shared/config.py`
  - Load environment variables
  - Track current module state
  - Manage file paths
- [ ] Implement `shared/utils/openai_helper.py`
  - OpenAI API client wrapper
  - Chat completion with function calling
  - Error handling and retries
- [ ] Implement `shared/utils/agent_persistence.py`
  - Save agent state to JSON
  - Load agent state
  - Export/import conversation history

### Phase 3: Tools Implementation
- [ ] Implement `shared/tools/file_tools.py`
  - `list_directory(path)` - List files in directory
  - `read_file(path)` - Read file contents
  - `search_in_file(path, query)` - Search text in file
  - `move_file(source, destination)` - Move file
  - `rename_file(old_path, new_path)` - Rename file
  - `delete_file(path)` - Delete file (with confirmation)
  - `create_folder(path)` - Create new directory
  - `get_file_metadata(path)` - Get file size, modified date, etc.

- [ ] Implement `shared/tools/search_tools.py`
  - `web_search(query)` - Simple web search (using DuckDuckGo or similar)
  - `search_files_by_content(directory, query)` - Find files containing text

- [ ] Implement `shared/tools/hash_tools.py`
  - `calculate_file_hash(path)` - MD5/SHA256 hash
  - `compare_files(path1, path2)` - Check if files are identical
  - `find_duplicates_in_folder(directory)` - Find all duplicate files
  - `calculate_similarity_score(path1, path2)` - Fuzzy match for text files

### Phase 4: Agent Classes
- [ ] Implement `shared/agents/base_agent.py`
  - Base class with common functionality
  - OpenAI client initialization
  - Conversation history management
  - Tool execution framework
  - Abstract methods for subclasses

- [ ] Implement `shared/agents/utility_agent.py` (Module 2)
  - Inherits from BaseAgent
  - Tools: read_file, list_directory, search_in_file, get_file_metadata
  - Conversation loop
  - Export configuration method

- [ ] Implement `shared/agents/orchestrator_agent.py` (Module 3)
  - Inherits from utility_agent (or BaseAgent)
  - NO direct file tools
  - Tools: delegate_to_file_manager, delegate_to_comprehender, delegate_to_duplicate_detector
  - Sub-agent management
  - Task decomposition logic

- [ ] Implement `shared/agents/file_manager_agent.py`
  - Inherits from BaseAgent
  - Tools: move_file, rename_file, delete_file, create_folder
  - Confirmation prompts for destructive operations

- [ ] Implement `shared/agents/file_comprehender_agent.py`
  - Inherits from BaseAgent
  - Tools: read_file, search_in_file, web_search, get_file_metadata

- [ ] Implement `shared/agents/duplicate_detector_agent.py`
  - Inherits from BaseAgent
  - Tools: calculate_file_hash, compare_files, find_duplicates_in_folder, calculate_similarity_score

### Phase 5: Jupyter Notebooks
- [ ] Create `module1_intro.ipynb`
  - Section 1: What is an AI Agent?
  - Section 2: Agent Components (Tools, Memory, Planning)
  - Section 3: Real-world Examples
  - Section 4: Tech Stack Overview
  - Section 5: Environment Setup
  - Section 6: First OpenAI API Call
  - Section 7: Function Calling Introduction
  - Section 8: Exercise: Simple calculator agent

- [ ] Create `module2_utility_agent.ipynb`
  - Section 1: Review of Module 1
  - Section 2: Designing Tools
  - Section 3: Implementing the Utility Agent
  - Section 4: Testing with Sample Files
  - Section 5: Conversation Loop
  - Section 6: Exercise: Extend the agent with new tools
  - Section 7: Export Agent Configuration

- [ ] Create `module3_multi_agent.ipynb`
  - Section 1: Introduction to Multi-Agent Systems
  - Section 2: Agent Specialization Pattern
  - Section 3: Implementing Sub-Agents
  - Section 4: Building the Orchestrator
  - Section 5: Inter-Agent Communication
  - Section 6: Testing Complex Workflows
  - Section 7: Exercise: Add a 4th specialized agent

### Phase 6: UI Application
- [ ] Implement `ui/app.py` (Streamlit)
  - Module selector (tabs or dropdown)
  - Module 2 interface: Simple chat with utility agent
  - Module 3 interface: Chat with orchestrator, show delegations
  - Agent state management
  - Conversation history display
  - Clear/reset functionality

- [ ] Create `ui/static/style.css` (optional)
  - Custom styling for better UX

- [ ] Create `ui/requirements.txt`
  - Streamlit and UI-specific dependencies

### Phase 7: Sample Data
- [ ] Create sample files in `sample_files/`
  - 5-10 text documents (some duplicates)
  - 3-5 images (some duplicates)
  - JSON/YAML config files
  - README explaining the sample data

### Phase 8: Documentation
- [ ] Create comprehensive `README.md`
  - Workshop overview
  - Prerequisites
  - Setup instructions (environment, API keys)
  - How to run notebooks
  - How to launch UI
  - Troubleshooting section
  - Additional resources

- [ ] Add inline comments to all code
- [ ] Create docstrings for all functions/classes
- [ ] Add markdown explanations in notebooks

### Phase 9: Testing & Validation
- [ ] Test all tools individually
- [ ] Test Module 2 agent end-to-end
- [ ] Test Module 3 multi-agent system
- [ ] Test UI in both modes
- [ ] Verify all notebooks run without errors
- [ ] Test with different OpenAI models (gpt-3.5-turbo, gpt-4)

### Phase 10: Workshop Materials
- [ ] Create instructor guide
  - Timing for each module
  - Key teaching points
  - Common student questions
  - Troubleshooting tips

- [ ] Create student handout
  - Workshop objectives
  - Key concepts summary
  - API reference for tools
  - Extension ideas

---

## Key Implementation Decisions

### 1. OpenAI Function Calling
We use OpenAI's native function calling feature (not LangChain) to keep it simple and educational.

### 2. Agent Communication Protocol
Sub-agents don't directly communicate. The orchestrator:
1. Receives user request
2. Plans task decomposition
3. Calls sub-agents sequentially
4. Aggregates results
5. Responds to user

### 3. Safety Considerations
- File operations limited to specified directories
- Confirmation required for delete operations
- Read-only by default in Module 2
- Clear permission boundaries

### 4. Module 2 → Module 3 Transition
The utility agent from Module 2 is "upgraded" to an orchestrator by:
- Removing direct file reading tools
- Adding delegation tools
- Adding planning capabilities
- Keeping conversation/thinking abilities

---

## Timeline Estimate

**Preparation (Pre-workshop):**
- Implementation: 8-12 hours
- Testing: 2-3 hours
- Documentation: 2-3 hours
- **Total: ~15-18 hours**

**Workshop Delivery:**
- Module 1: 45-60 minutes
- Module 2: 90-120 minutes
- Break: 15 minutes
- Module 3: 120-150 minutes
- Q&A + Exploration: 30 minutes
- **Total: ~5-6 hours** (full day workshop)

---

## Extension Ideas for Advanced Students

1. **Add Memory System**: Implement persistent memory across sessions
2. **Add New Sub-Agents**: Image analyzer, code reviewer, data analyzer
3. **Web UI Enhancement**: Real-time agent thought visualization
4. **Tool Versioning**: Allow tools to be upgraded without breaking agents
5. **Multi-User Support**: Multiple students using same agent system
6. **Agent Evaluation**: Metrics for agent performance
7. **Custom LLM Integration**: Use local models instead of OpenAI

---

## Resources for Students

### During Workshop
- [OpenAI Function Calling Guide](https://platform.openai.com/docs/guides/function-calling)
- [Microsoft AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners)
- Workshop GitHub Repository (this project)

### Post-Workshop
- [LangChain Documentation](https://python.langchain.com/)
- [AutoGen Framework](https://microsoft.github.io/autogen/)
- [DeepLearning.AI Courses](https://www.deeplearning.ai/)
- [Prompt Engineering Guide](https://www.promptingguide.ai/)

---

## Success Criteria

Students should be able to:
- ✅ Explain what an AI agent is and how it differs from a chatbot
- ✅ Implement tools/functions for agents
- ✅ Build a working single-purpose agent
- ✅ Understand multi-agent architecture
- ✅ Create specialized agents with different capabilities
- ✅ Build an orchestrator that delegates tasks
- ✅ Use OpenAI API with function calling
- ✅ Handle errors and edge cases in agent systems

---

**Last Updated:** 2025-10-30
**Workshop Version:** 1.0
**Instructor:** Luke Guo
**Course:** CS124H
