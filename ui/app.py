"""
Streamlit UI for CS124H GenAI Workshop
Single-page interface that switches between Module 2 and Module 3 modes.
"""

import streamlit as st
import sys
from pathlib import Path

# Add parent directory to path to import shared modules
sys.path.insert(0, str(Path(__file__).parent.parent))

from shared.agents.utility_agent import create_utility_agent
from shared.agents.orchestrator_agent import create_orchestrator_agent
from shared.config import Config
from shared.utils.agent_persistence import AgentPersistence


def initialize_session_state():
    """Initialize Streamlit session state variables."""
    if "current_module" not in st.session_state:
        st.session_state.current_module = "Module 2"

    if "utility_agent" not in st.session_state:
        st.session_state.utility_agent = None

    if "orchestrator_agent" not in st.session_state:
        st.session_state.orchestrator_agent = None

    if "messages_module2" not in st.session_state:
        st.session_state.messages_module2 = []

    if "messages_module3" not in st.session_state:
        st.session_state.messages_module3 = []


def create_agents():
    """Create agents if they don't exist."""
    working_dir = Config.DEFAULT_WORKING_DIRECTORY

    if st.session_state.utility_agent is None:
        st.session_state.utility_agent = create_utility_agent(working_dir)

    if st.session_state.orchestrator_agent is None:
        st.session_state.orchestrator_agent = create_orchestrator_agent(working_dir)


def module2_interface():
    """Module 2 Interface - Simple chat with Utility Agent."""
    st.header("Module 2: Utility Agent")
    st.markdown("""
    **Interact with your Utility Agent!**

    This agent can:
    - 📂 List files and directories
    - 📄 Read file contents
    - 🔍 Search within files
    - ℹ️ Get file metadata

    Try asking:
    - "What files are in the sample_files directory?"
    - "Read the contents of report1.txt"
    - "Search for the word 'important' in notes.md"
    """)

    # Display chat messages
    for message in st.session_state.messages_module2:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Chat input
    if prompt := st.chat_input("Ask about your files..."):
        # Add user message
        st.session_state.messages_module2.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # Get agent response
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                try:
                    response = st.session_state.utility_agent.chat(prompt)
                    st.markdown(response)
                    st.session_state.messages_module2.append({
                        "role": "assistant",
                        "content": response
                    })
                except Exception as e:
                    error_msg = f"Error: {str(e)}"
                    st.error(error_msg)
                    st.session_state.messages_module2.append({
                        "role": "assistant",
                        "content": error_msg
                    })

    # Sidebar controls
    with st.sidebar:
        st.subheader("Module 2 Controls")

        if st.button("Clear Chat History"):
            st.session_state.messages_module2 = []
            st.session_state.utility_agent.clear_history()
            st.rerun()

        if st.button("Export Agent"):
            persistence = AgentPersistence()
            filepath = persistence.save_agent_state(
                agent_name="utility_agent",
                conversation_history=st.session_state.utility_agent.get_conversation_history(),
                config=st.session_state.utility_agent.get_config()
            )
            st.success(f"Agent exported!")
            st.info(f"Saved to: {filepath}")


def module3_interface():
    """Module 3 Interface - Chat with Orchestrator and Sub-Agents."""
    st.header("Module 3: Multi-Agent Orchestration")
    st.markdown("""
    **Interact with the Orchestrator Agent!**

    The orchestrator coordinates three specialized agents:
    - 🗂️ **File Manager**: Move, rename, delete files, create folders
    - 📖 **File Comprehender**: Read files, search content, web search
    - 🔍 **Duplicate Detector**: Find duplicate and similar files

    Try asking:
    - "Find all duplicate files in sample_files"
    - "Read report1.txt and summarize it"
    - "Organize the files by type"
    - "Find and delete duplicate files"
    """)

    # Display chat messages
    for message in st.session_state.messages_module3:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Chat input
    if prompt := st.chat_input("Give the orchestrator a complex task..."):
        # Add user message
        st.session_state.messages_module3.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # Get agent response
        with st.chat_message("assistant"):
            with st.spinner("Orchestrator is planning and delegating..."):
                try:
                    response = st.session_state.orchestrator_agent.chat(prompt)
                    st.markdown(response)
                    st.session_state.messages_module3.append({
                        "role": "assistant",
                        "content": response
                    })
                except Exception as e:
                    error_msg = f"Error: {str(e)}"
                    st.error(error_msg)
                    st.session_state.messages_module3.append({
                        "role": "assistant",
                        "content": error_msg
                    })

    # Sidebar controls
    with st.sidebar:
        st.subheader("Module 3 Controls")

        if st.button("Clear Chat History"):
            st.session_state.messages_module3 = []
            st.session_state.orchestrator_agent.clear_history()
            # Also clear sub-agent histories
            for agent in st.session_state.orchestrator_agent.get_sub_agents().values():
                agent.clear_history()
            st.rerun()

        # Show sub-agent status
        st.markdown("---")
        st.markdown("**Sub-Agents Status:**")
        sub_agents = st.session_state.orchestrator_agent.get_sub_agents()

        for name, agent in sub_agents.items():
            history_count = len(agent.get_conversation_history()) - 1  # Exclude system message
            st.markdown(f"- **{agent.name}**: {history_count} interactions")


def main():
    """Main application function."""
    # Page config
    st.set_page_config(
        page_title="CS124H GenAI Workshop",
        page_icon="🤖",
        layout="wide",
        initial_sidebar_state="expanded"
    )

    # Initialize
    initialize_session_state()

    # Validate configuration
    try:
        Config.validate()
    except ValueError as e:
        st.error(f"Configuration Error: {e}")
        st.stop()

    # Create agents
    try:
        create_agents()
    except Exception as e:
        st.error(f"Error creating agents: {e}")
        st.stop()

    # Title and module selector
    st.title("🤖 CS124H GenAI Workshop: AI Agents")

    # Sidebar
    with st.sidebar:
        st.image("https://via.placeholder.com/300x100/4A90E2/FFFFFF?text=CS124H+Workshop", use_container_width=True)

        st.markdown("---")

        # Module selector
        st.subheader("Select Module")
        module = st.radio(
            "Current Module:",
            ["Module 2", "Module 3"],
            index=0 if st.session_state.current_module == "Module 2" else 1,
            help="Switch between Module 2 (single agent) and Module 3 (multi-agent)"
        )

        if module != st.session_state.current_module:
            st.session_state.current_module = module
            st.rerun()

        st.markdown("---")

        # Info
        st.markdown("### 📚 Workshop Info")
        st.markdown(f"**Working Directory:**")
        st.code(Config.DEFAULT_WORKING_DIRECTORY, language="")

        st.markdown(f"**Model:**")
        st.code(Config.OPENAI_MODEL, language="")

        st.markdown("---")
        st.markdown("Built with Streamlit • Powered by OpenAI")

    # Display appropriate module interface
    if st.session_state.current_module == "Module 2":
        module2_interface()
    else:
        module3_interface()


if __name__ == "__main__":
    main()
