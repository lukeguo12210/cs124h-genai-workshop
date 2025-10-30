# Workshop UI

Streamlit-based web interface for the CS124H GenAI Workshop.

## Running the UI

1. Make sure you've installed all dependencies:
   ```bash
   cd ..
   pip install -r requirements.txt
   ```

2. Set up your `.env` file with OpenAI API key (in the project root)

3. Run the Streamlit app:
   ```bash
   streamlit run app.py
   ```

4. Open your browser to `http://localhost:8501`

## Features

### Module 2 Mode
- Chat with a single Utility Agent
- Test file reading capabilities
- Export agent state

### Module 3 Mode
- Chat with Orchestrator Agent
- See agent delegation in action
- Monitor sub-agent interactions
- Handle complex multi-step tasks

## Tips

- Use the sidebar to switch between modules
- Clear chat history to start fresh
- Check the terminal/console for detailed agent communication logs
