"""
Utility Agent (Module 2)
A single-purpose agent with file reading capabilities.
"""

from shared.agents.base_agent import BaseAgent
from shared.tools.file_tools import (
    list_directory,
    read_file,
    search_in_file,
    get_file_metadata,
    FILE_TOOLS_SCHEMAS
)


class UtilityAgent(BaseAgent):
    """
    Utility Agent for Module 2.
    Can read files, list directories, search content, and answer questions about files.
    """

    def __init__(self, working_directory: str = None):
        """
        Initialize Utility Agent.

        Args:
            working_directory: Directory the agent can access
        """
        # Define system message
        system_message = f"""You are a helpful file assistant agent. Your role is to help users understand and explore their files.

You have access to the following capabilities:
- List files and directories
- Read file contents
- Search for text within files
- Get file metadata (size, dates, type)

Working Directory: {working_directory or "default sample_files directory"}

Guidelines:
- Be helpful and concise in your responses
- When asked about files, use your tools to provide accurate information
- If a file doesn't exist, politely inform the user
- Suggest relevant actions based on user queries
- Always confirm file paths before operations
"""

        # Define available tools (only read operations for Module 2)
        tools = {
            "list_directory": list_directory,
            "read_file": read_file,
            "search_in_file": search_in_file,
            "get_file_metadata": get_file_metadata
        }

        # Get only the read-related tool schemas
        tool_schemas = [
            schema for schema in FILE_TOOLS_SCHEMAS
            if schema["name"] in tools.keys()
        ]

        # Initialize base agent
        super().__init__(
            name="UtilityAgent",
            system_message=system_message,
            tools=tools,
            tool_schemas=tool_schemas,
            working_directory=working_directory
        )

    def list_files(self, path: str = None) -> dict:
        """
        Convenience method to list files in a directory.

        Args:
            path: Directory path (defaults to working_directory)

        Returns:
            Result dictionary
        """
        target_path = path or self.working_directory
        return self.execute_tool("list_directory", path=target_path)

    def read(self, path: str, max_chars: int = 5000) -> dict:
        """
        Convenience method to read a file.

        Args:
            path: File path
            max_chars: Maximum characters to read

        Returns:
            Result dictionary
        """
        return self.execute_tool("read_file", path=path, max_chars=max_chars)

    def search(self, path: str, query: str, case_sensitive: bool = False) -> dict:
        """
        Convenience method to search in a file.

        Args:
            path: File path
            query: Search query
            case_sensitive: Case-sensitive search

        Returns:
            Result dictionary
        """
        return self.execute_tool(
            "search_in_file",
            path=path,
            query=query,
            case_sensitive=case_sensitive
        )


# Factory function for easy creation
def create_utility_agent(working_directory: str = None) -> UtilityAgent:
    """
    Create and return a Utility Agent.

    Args:
        working_directory: Directory the agent can access

    Returns:
        Configured UtilityAgent instance
    """
    return UtilityAgent(working_directory=working_directory)
