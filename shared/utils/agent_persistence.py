"""
Agent Persistence Module
Handles saving and loading agent state, conversation history, and configuration.
"""

import json
from pathlib import Path
from typing import Dict, List, Any, Optional
from datetime import datetime


class AgentPersistence:
    """
    Handles saving and loading agent state.
    """

    def __init__(self, state_dir: Optional[Path] = None):
        """
        Initialize persistence handler.

        Args:
            state_dir: Directory to save agent states (defaults to ./agent_states)
        """
        if state_dir is None:
            from shared.config import Config
            state_dir = Config.AGENT_STATE_DIR

        self.state_dir = Path(state_dir)
        self.state_dir.mkdir(exist_ok=True)

    def save_agent_state(
        self,
        agent_name: str,
        conversation_history: List[Dict[str, str]],
        config: Dict[str, Any],
        metadata: Optional[Dict[str, Any]] = None
    ) -> str:
        """
        Save agent state to JSON file.

        Args:
            agent_name: Name of the agent
            conversation_history: List of conversation messages
            config: Agent configuration dictionary
            metadata: Optional metadata (working_directory, etc.)

        Returns:
            Path to saved state file
        """
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{agent_name}_{timestamp}.json"
        filepath = self.state_dir / filename

        state = {
            "agent_name": agent_name,
            "timestamp": timestamp,
            "conversation_history": conversation_history,
            "config": config,
            "metadata": metadata or {}
        }

        with open(filepath, "w") as f:
            json.dump(state, f, indent=2)

        print(f"Agent state saved to: {filepath}")
        return str(filepath)

    def load_agent_state(self, filepath: str) -> Dict[str, Any]:
        """
        Load agent state from JSON file.

        Args:
            filepath: Path to state file

        Returns:
            Dictionary containing agent state
        """
        with open(filepath, "r") as f:
            state = json.load(f)

        print(f"Agent state loaded from: {filepath}")
        return state

    def list_saved_states(self, agent_name: Optional[str] = None) -> List[str]:
        """
        List all saved agent states.

        Args:
            agent_name: Optional filter by agent name

        Returns:
            List of state file paths
        """
        if agent_name:
            pattern = f"{agent_name}_*.json"
        else:
            pattern = "*.json"

        files = sorted(self.state_dir.glob(pattern), key=lambda p: p.stat().st_mtime, reverse=True)
        return [str(f) for f in files]

    def get_latest_state(self, agent_name: str) -> Optional[str]:
        """
        Get the most recent state file for an agent.

        Args:
            agent_name: Name of the agent

        Returns:
            Path to latest state file, or None if not found
        """
        states = self.list_saved_states(agent_name)
        return states[0] if states else None

    def export_conversation(
        self,
        conversation_history: List[Dict[str, str]],
        output_path: str,
        format: str = "json"
    ):
        """
        Export conversation history to file.

        Args:
            conversation_history: List of conversation messages
            output_path: Path to output file
            format: Export format ('json' or 'txt')
        """
        output_path = Path(output_path)

        if format == "json":
            with open(output_path, "w") as f:
                json.dump(conversation_history, f, indent=2)

        elif format == "txt":
            with open(output_path, "w") as f:
                for msg in conversation_history:
                    role = msg.get("role", "unknown").upper()
                    content = msg.get("content", "")
                    f.write(f"{role}:\n{content}\n\n")

        else:
            raise ValueError(f"Unsupported format: {format}")

        print(f"Conversation exported to: {output_path}")


# Convenience functions
def save_agent(agent_name: str, conversation_history: List[Dict], config: Dict) -> str:
    """Quick save function."""
    persistence = AgentPersistence()
    return persistence.save_agent_state(agent_name, conversation_history, config)


def load_agent(filepath: str) -> Dict:
    """Quick load function."""
    persistence = AgentPersistence()
    return persistence.load_agent_state(filepath)


def get_latest_agent(agent_name: str) -> Optional[Dict]:
    """Get latest saved state for an agent."""
    persistence = AgentPersistence()
    latest = persistence.get_latest_state(agent_name)
    if latest:
        return persistence.load_agent_state(latest)
    return None
