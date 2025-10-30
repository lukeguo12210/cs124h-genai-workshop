"""
Base Agent Class
Provides common functionality for all agent types.
"""

from typing import List, Dict, Any, Callable, Optional
from shared.utils.openai_helper import OpenAIHelper
from shared.config import Config


class BaseAgent:
    """
    Base class for all agents.
    Provides common functionality like conversation management and tool execution.
    """

    def __init__(
        self,
        name: str,
        system_message: str,
        tools: Dict[str, Callable] = None,
        tool_schemas: List[Dict[str, Any]] = None,
        working_directory: Optional[str] = None
    ):
        """
        Initialize base agent.

        Args:
            name: Name of the agent
            system_message: System message defining agent behavior
            tools: Dictionary of tool name -> function
            tool_schemas: List of OpenAI function schemas
            working_directory: Directory agent can access
        """
        self.name = name
        self.system_message = system_message
        self.tools = tools or {}
        self.tool_schemas = tool_schemas or []
        self.working_directory = working_directory or Config.DEFAULT_WORKING_DIRECTORY

        # Initialize OpenAI helper
        self.openai_helper = OpenAIHelper()

        # Conversation history
        self.conversation_history = [
            {"role": "system", "content": system_message}
        ]

    def add_message(self, role: str, content: str):
        """
        Add a message to conversation history.

        Args:
            role: Message role ('user', 'assistant', 'system')
            content: Message content
        """
        self.conversation_history.append({
            "role": role,
            "content": content
        })

    def get_conversation_history(self) -> List[Dict[str, str]]:
        """Get the full conversation history."""
        return self.conversation_history

    def clear_history(self):
        """Clear conversation history (keep system message)."""
        self.conversation_history = [
            {"role": "system", "content": self.system_message}
        ]

    def chat(self, user_message: str, max_iterations: int = 5) -> str:
        """
        Send a message and get a response (with function calling support).

        Args:
            user_message: User's message
            max_iterations: Maximum function calling iterations

        Returns:
            Agent's response
        """
        # Add user message to history
        self.add_message("user", user_message)

        # Run conversation with function calling
        response, updated_history = self.openai_helper.run_conversation(
            messages=self.conversation_history,
            functions=self.tool_schemas,
            available_functions=self.tools,
            max_iterations=max_iterations
        )

        # Update conversation history
        self.conversation_history = updated_history

        # Add final response to history
        self.add_message("assistant", response)

        return response

    def execute_tool(self, tool_name: str, **kwargs) -> Any:
        """
        Execute a tool directly.

        Args:
            tool_name: Name of the tool
            **kwargs: Tool arguments

        Returns:
            Tool execution result
        """
        if tool_name not in self.tools:
            return {"error": f"Tool '{tool_name}' not found"}

        try:
            return self.tools[tool_name](**kwargs)
        except Exception as e:
            return {"error": f"Tool execution error: {str(e)}"}

    def get_config(self) -> Dict[str, Any]:
        """
        Get agent configuration for persistence.

        Returns:
            Configuration dictionary
        """
        return {
            "name": self.name,
            "system_message": self.system_message,
            "working_directory": self.working_directory,
            "tool_names": list(self.tools.keys())
        }

    def __repr__(self):
        return f"<{self.__class__.__name__} name='{self.name}' tools={len(self.tools)}>"
