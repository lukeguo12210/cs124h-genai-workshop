"""
File Comprehender Agent (Module 3 Sub-Agent)
Specialized agent for reading and understanding file contents, plus web search.
"""

from shared.agents.base_agent import BaseAgent
from shared.tools.file_tools import (
    read_file,
    search_in_file,
    get_file_metadata,
    list_directory,
    FILE_TOOLS_SCHEMAS
)
from shared.tools.search_tools import (
    web_search,
    search_files_by_content,
    SEARCH_TOOLS_SCHEMAS
)


class FileComprehenderAgent(BaseAgent):
    """
    File Comprehender Agent - reads and understands file contents.
    """

    def __init__(self, working_directory: str = None):
        """
        Initialize File Comprehender Agent.

        Args:
            working_directory: Directory the agent can access
        """
        system_message = f"""You are a File Comprehender agent specialized in reading and understanding files.

Your capabilities:
- Read file contents
- Search for text within specific files
- Search for text across multiple files in a directory
- Get file metadata
- Perform web searches for additional information
- List directory contents

Working Directory: {working_directory or "default sample_files directory"}

Guidelines:
- Provide clear summaries of file contents
- Extract key information when asked
- Use web search to supplement file information when helpful
- Be thorough in your analysis
- Handle both text and structured data files
- Suggest related files or information when relevant
"""

        # Define available tools (read and search operations)
        tools = {
            "read_file": read_file,
            "search_in_file": search_in_file,
            "get_file_metadata": get_file_metadata,
            "list_directory": list_directory,
            "web_search": web_search,
            "search_files_by_content": search_files_by_content
        }

        # Combine tool schemas from both file_tools and search_tools
        file_tool_schemas = [
            schema for schema in FILE_TOOLS_SCHEMAS
            if schema["name"] in ["read_file", "search_in_file", "get_file_metadata", "list_directory"]
        ]
        search_tool_schemas = SEARCH_TOOLS_SCHEMAS

        tool_schemas = file_tool_schemas + search_tool_schemas

        super().__init__(
            name="FileComprehenderAgent",
            system_message=system_message,
            tools=tools,
            tool_schemas=tool_schemas,
            working_directory=working_directory
        )


def create_file_comprehender_agent(working_directory: str = None) -> FileComprehenderAgent:
    """Create and return a File Comprehender Agent."""
    return FileComprehenderAgent(working_directory=working_directory)
