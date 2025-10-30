# Repository Organization

This repository is organized for **student use**, with instructor materials moved to `/bump`.

## Student-Facing Files (Root Directory)

### 📖 Documentation
- **README.md** - Main setup guide and workshop overview
- **CHATANYWHERE_SETUP.md** - Free API setup instructions (no credit card!)
- **QUICK_REFERENCE.md** - Handy cheat sheet for workshop

### ⚙️ Setup & Configuration
- **.env.example** - Template for API configuration
- **requirements.txt** - Python dependencies
- **.gitignore** - Git ignore rules
- **test_setup.py** - Verification script to test your setup

### 📓 Workshop Modules
- **module1_intro.ipynb** - Module 1: Introduction to AI Agents
- **module2_utility_agent.ipynb** - Module 2: Build a Utility Agent
- **module3_multi_agent.ipynb** - Module 3: Multi-Agent Orchestration

### 🤖 Code (shared/)
All the Python code for agents, tools, and utilities:
- `shared/agents/` - Agent classes
- `shared/tools/` - Tool functions
- `shared/utils/` - Helper utilities
- `shared/config.py` - Configuration management

### 🖥️ Web Interface (ui/)
- `ui/app.py` - Streamlit web interface
- `ui/static/` - CSS styling
- `ui/README.md` - UI documentation

### 📦 Test Data (sample_files/)
Sample files for testing your agents:
- `documents/` - Text files and reports
- `misc/` - JSON and YAML files
- Includes intentional duplicates for testing

---

## Instructor Materials (/bump)

**For instructors only - students don't need to access these**

### What's in /bump:
- **WORKSHOP_PLAN.md** - Detailed teaching plan, timing, and implementation guide
- **SETUP_COMPLETE.md** - Setup summary and instructor checklist
- **README.md** - Instructor guide with teaching tips and troubleshooting
- **readme.json** - Internal metadata (placeholder)

### When to use /bump files:
- Planning workshop delivery
- Understanding module dependencies
- Preparing for common student questions
- Customizing the workshop
- Budget planning for API usage

---

## File Count

**Student Files**: ~35 files
**Instructor Files**: 4 files in `/bump`

---

## Quick Links for Students

Start here:
1. 📖 [README.md](README.md) - Setup instructions
2. 🆓 [CHATANYWHERE_SETUP.md](CHATANYWHERE_SETUP.md) - Get free API key
3. 📝 [QUICK_REFERENCE.md](QUICK_REFERENCE.md) - Cheat sheet
4. ✅ Run `python test_setup.py` to verify setup
5. 🚀 Open `module1_intro.ipynb` to start!

---

## Quick Links for Instructors

Start here:
1. 📖 [bump/README.md](bump/README.md) - Instructor overview
2. 📋 [bump/WORKSHOP_PLAN.md](bump/WORKSHOP_PLAN.md) - Detailed teaching plan
3. ✅ [bump/SETUP_COMPLETE.md](bump/SETUP_COMPLETE.md) - Verification guide

---

**Last Updated**: 2025-10-30
