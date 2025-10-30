"""
Duplicate Detector Agent (Module 3 Sub-Agent)
Specialized agent for finding duplicate and similar files.
"""

from shared.agents.base_agent import BaseAgent
from shared.tools.hash_tools import (
    calculate_file_hash,
    compare_files,
    find_duplicates_in_folder,
    calculate_similarity_score,
    find_similar_files,
    HASH_TOOLS_SCHEMAS
)
from shared.tools.file_tools import (
    list_directory,
    get_file_metadata,
    FILE_TOOLS_SCHEMAS
)


class DuplicateDetectorAgent(BaseAgent):
    """
    Duplicate Detector Agent - finds duplicate and similar files.
    """

    def __init__(self, working_directory: str = None):
        """
        Initialize Duplicate Detector Agent.

        Args:
            working_directory: Directory the agent can access
        """
        system_message = f"""You are a Duplicate Detector agent specialized in finding duplicate and similar files.

Your capabilities:
- Calculate file hashes (MD5, SHA1, SHA256)
- Compare two files to check if they're identical
- Find all duplicate files in a directory (exact matches)
- Calculate similarity scores between text files
- Find files with similar content (fuzzy matching)
- Get file metadata for analysis

Working Directory: {working_directory or "default sample_files directory"}

Guidelines:
- Clearly report duplicate files and wasted space
- Distinguish between exact duplicates and similar files
- Provide actionable recommendations (which files to keep/delete)
- Sort results by importance (e.g., wasted space, similarity)
- Explain your findings in user-friendly terms
- Always verify paths before suggesting deletions
"""

        # Define available tools (hash and duplicate detection)
        tools = {
            "calculate_file_hash": calculate_file_hash,
            "compare_files": compare_files,
            "find_duplicates_in_folder": find_duplicates_in_folder,
            "calculate_similarity_score": calculate_similarity_score,
            "find_similar_files": find_similar_files,
            "list_directory": list_directory,
            "get_file_metadata": get_file_metadata
        }

        # Combine tool schemas
        hash_tool_schemas = HASH_TOOLS_SCHEMAS
        file_tool_schemas = [
            schema for schema in FILE_TOOLS_SCHEMAS
            if schema["name"] in ["list_directory", "get_file_metadata"]
        ]

        tool_schemas = hash_tool_schemas + file_tool_schemas

        super().__init__(
            name="DuplicateDetectorAgent",
            system_message=system_message,
            tools=tools,
            tool_schemas=tool_schemas,
            working_directory=working_directory
        )


def create_duplicate_detector_agent(working_directory: str = None) -> DuplicateDetectorAgent:
    """Create and return a Duplicate Detector Agent."""
    return DuplicateDetectorAgent(working_directory=working_directory)
