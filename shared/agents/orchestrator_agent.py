"""
Orchestrator Agent (Module 3)
Coordinates multiple specialized agents to complete complex tasks.
"""

import json
from typing import Dict, Any
from shared.agents.base_agent import BaseAgent
from shared.agents.file_manager_agent import FileManagerAgent
from shared.agents.file_comprehender_agent import FileComprehenderAgent
from shared.agents.duplicate_detector_agent import DuplicateDetectorAgent


class OrchestratorAgent(BaseAgent):
    """
    Orchestrator Agent - delegates tasks to specialized sub-agents.
    Modified version of UtilityAgent without direct file access.
    """

    def __init__(self, working_directory: str = None):
        """
        Initialize Orchestrator Agent.

        Args:
            working_directory: Directory the agent can access
        """
        system_message = f"""You are an Orchestrator agent that coordinates specialized sub-agents to complete complex tasks.

You DO NOT have direct access to files. Instead, you delegate tasks to three specialized agents:

1. **File Manager Agent**: Handles file operations
   - Move files
   - Rename files
   - Delete files (with confirmation)
   - Create folders

2. **File Comprehender Agent**: Reads and understands files
   - Read file contents
   - Search within files
   - Search across multiple files
   - Web search for additional information

3. **Duplicate Detector Agent**: Finds duplicates and similar files
   - Calculate file hashes
   - Compare files
   - Find exact duplicates
   - Find similar files (fuzzy matching)

Working Directory: {working_directory or "default sample_files directory"}

Your role:
- Understand user requests and break them into sub-tasks
- Determine which agent(s) should handle each sub-task
- Delegate tasks to the appropriate agents
- Coordinate between agents when needed
- Aggregate results and provide coherent responses to the user
- Plan multi-step operations logically

Guidelines:
- Think through complex tasks step-by-step
- Delegate to the most appropriate agent for each operation
- Gather information before making changes
- Confirm destructive operations with the user
- Provide clear summaries of what was accomplished
"""

        # Initialize sub-agents
        self.file_manager = FileManagerAgent(working_directory)
        self.file_comprehender = FileComprehenderAgent(working_directory)
        self.duplicate_detector = DuplicateDetectorAgent(working_directory)

        # Define delegation tools
        tools = {
            "delegate_to_file_manager": self._delegate_to_file_manager,
            "delegate_to_file_comprehender": self._delegate_to_file_comprehender,
            "delegate_to_duplicate_detector": self._delegate_to_duplicate_detector
        }

        # Define tool schemas for delegation
        tool_schemas = [
            {
                "name": "delegate_to_file_manager",
                "description": "Delegate a file management task (move, rename, delete, create folder) to the File Manager agent",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "task_description": {
                            "type": "string",
                            "description": "Description of the file management task to perform"
                        }
                    },
                    "required": ["task_description"]
                }
            },
            {
                "name": "delegate_to_file_comprehender",
                "description": "Delegate a file reading/understanding task to the File Comprehender agent",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "task_description": {
                            "type": "string",
                            "description": "Description of what to read or understand about files"
                        }
                    },
                    "required": ["task_description"]
                }
            },
            {
                "name": "delegate_to_duplicate_detector",
                "description": "Delegate a duplicate detection task to the Duplicate Detector agent",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "task_description": {
                            "type": "string",
                            "description": "Description of the duplicate detection task"
                        }
                    },
                    "required": ["task_description"]
                }
            }
        ]

        super().__init__(
            name="OrchestratorAgent",
            system_message=system_message,
            tools=tools,
            tool_schemas=tool_schemas,
            working_directory=working_directory
        )

    def _delegate_to_file_manager(self, task_description: str) -> Dict[str, Any]:
        """
        Delegate a task to the File Manager agent.

        Args:
            task_description: Description of the task

        Returns:
            Result from File Manager agent
        """
        print(f"\n[Orchestrator → File Manager] {task_description}")

        try:
            response = self.file_manager.chat(task_description)
            result = {
                "agent": "FileManager",
                "response": response,
                "success": True
            }
        except Exception as e:
            result = {
                "agent": "FileManager",
                "error": str(e),
                "success": False
            }

        print(f"[File Manager → Orchestrator] {result}")
        return result

    def _delegate_to_file_comprehender(self, task_description: str) -> Dict[str, Any]:
        """
        Delegate a task to the File Comprehender agent.

        Args:
            task_description: Description of the task

        Returns:
            Result from File Comprehender agent
        """
        print(f"\n[Orchestrator → File Comprehender] {task_description}")

        try:
            response = self.file_comprehender.chat(task_description)
            result = {
                "agent": "FileComprehender",
                "response": response,
                "success": True
            }
        except Exception as e:
            result = {
                "agent": "FileComprehender",
                "error": str(e),
                "success": False
            }

        print(f"[File Comprehender → Orchestrator] {result}")
        return result

    def _delegate_to_duplicate_detector(self, task_description: str) -> Dict[str, Any]:
        """
        Delegate a task to the Duplicate Detector agent.

        Args:
            task_description: Description of the task

        Returns:
            Result from Duplicate Detector agent
        """
        print(f"\n[Orchestrator → Duplicate Detector] {task_description}")

        try:
            response = self.duplicate_detector.chat(task_description)
            result = {
                "agent": "DuplicateDetector",
                "response": response,
                "success": True
            }
        except Exception as e:
            result = {
                "agent": "DuplicateDetector",
                "error": str(e),
                "success": False
            }

        print(f"[Duplicate Detector → Orchestrator] {result}")
        return result

    def get_sub_agents(self) -> Dict[str, BaseAgent]:
        """Get all sub-agents."""
        return {
            "file_manager": self.file_manager,
            "file_comprehender": self.file_comprehender,
            "duplicate_detector": self.duplicate_detector
        }


def create_orchestrator_agent(working_directory: str = None) -> OrchestratorAgent:
    """Create and return an Orchestrator Agent."""
    return OrchestratorAgent(working_directory=working_directory)
