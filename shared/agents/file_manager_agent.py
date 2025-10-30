"""
File Manager Agent (Module 3 Sub-Agent)
Specialized agent for file system operations: move, rename, delete, create folders.
"""

from shared.agents.base_agent import BaseAgent
from shared.tools.file_tools import (
    move_file,
    rename_file,
    delete_file,
    create_folder,
    list_directory,
    FILE_TOOLS_SCHEMAS
)


class FileManagerAgent(BaseAgent):
    """
    File Manager Agent - handles file system modifications.
    """

    def __init__(self, working_directory: str = None):
        """
        Initialize File Manager Agent.

        Args:
            working_directory: Directory the agent can access
        """
        system_message = f"""You are a File Manager agent specialized in file system operations.

Your capabilities:
- Move files to different locations
- Rename files and directories
- Delete files and directories (with confirmation)
- Create new directories
- List directory contents

Working Directory: {working_directory or "default sample_files directory"}

Guidelines:
- Always confirm destructive operations (delete)
- Verify paths exist before operations
- Provide clear feedback on operation results
- Suggest safe alternatives when operations might be risky
- Be cautious with delete operations - always require explicit confirmation
"""

        # Define available tools (file management operations)
        tools = {
            "move_file": move_file,
            "rename_file": rename_file,
            "delete_file": delete_file,
            "create_folder": create_folder,
            "list_directory": list_directory  # Helpful for confirming operations
        }

        # Get relevant tool schemas
        tool_schemas = [
            schema for schema in FILE_TOOLS_SCHEMAS
            if schema["name"] in tools.keys()
        ]

        super().__init__(
            name="FileManagerAgent",
            system_message=system_message,
            tools=tools,
            tool_schemas=tool_schemas,
            working_directory=working_directory
        )


def create_file_manager_agent(working_directory: str = None) -> FileManagerAgent:
    """Create and return a File Manager Agent."""
    return FileManagerAgent(working_directory=working_directory)
