"""
File Tools Module
Provides file system operations for agents: read, list, move, rename, delete, etc.
"""

import os
import shutil
from pathlib import Path
from typing import Dict, List, Any, Optional
from datetime import datetime


def list_directory(path: str = ".") -> Dict[str, Any]:
    """
    List files and directories in the specified path.

    Args:
        path: Directory path to list (default: current directory)

    Returns:
        Dictionary with files, directories, and metadata
    """
    try:
        path_obj = Path(path).resolve()

        if not path_obj.exists():
            return {"error": f"Path does not exist: {path}"}

        if not path_obj.is_dir():
            return {"error": f"Path is not a directory: {path}"}

        files = []
        directories = []

        for item in path_obj.iterdir():
            item_info = {
                "name": item.name,
                "path": str(item),
                "size": item.stat().st_size if item.is_file() else None,
                "modified": datetime.fromtimestamp(item.stat().st_mtime).isoformat()
            }

            if item.is_file():
                files.append(item_info)
            elif item.is_dir():
                directories.append(item_info)

        return {
            "path": str(path_obj),
            "files": files,
            "directories": directories,
            "total_files": len(files),
            "total_directories": len(directories)
        }

    except Exception as e:
        return {"error": f"Error listing directory: {str(e)}"}


def read_file(path: str, max_chars: int = 5000) -> Dict[str, Any]:
    """
    Read contents of a text file.

    Args:
        path: Path to file to read
        max_chars: Maximum characters to read (default: 5000)

    Returns:
        Dictionary with file contents and metadata
    """
    try:
        file_path = Path(path).resolve()

        if not file_path.exists():
            return {"error": f"File does not exist: {path}"}

        if not file_path.is_file():
            return {"error": f"Path is not a file: {path}"}

        # Try to read as text
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read(max_chars)
                truncated = len(content) == max_chars

            return {
                "path": str(file_path),
                "content": content,
                "truncated": truncated,
                "size": file_path.stat().st_size,
                "modified": datetime.fromtimestamp(file_path.stat().st_mtime).isoformat()
            }

        except UnicodeDecodeError:
            return {"error": f"File is not a text file: {path}"}

    except Exception as e:
        return {"error": f"Error reading file: {str(e)}"}


def search_in_file(path: str, query: str, case_sensitive: bool = False) -> Dict[str, Any]:
    """
    Search for text within a file.

    Args:
        path: Path to file to search
        query: Text to search for
        case_sensitive: Whether search should be case-sensitive

    Returns:
        Dictionary with matching lines and line numbers
    """
    try:
        file_path = Path(path).resolve()

        if not file_path.exists():
            return {"error": f"File does not exist: {path}"}

        matches = []
        with open(file_path, "r", encoding="utf-8") as f:
            for line_num, line in enumerate(f, 1):
                search_line = line if case_sensitive else line.lower()
                search_query = query if case_sensitive else query.lower()

                if search_query in search_line:
                    matches.append({
                        "line_number": line_num,
                        "content": line.strip()
                    })

        return {
            "path": str(file_path),
            "query": query,
            "matches": matches,
            "total_matches": len(matches)
        }

    except Exception as e:
        return {"error": f"Error searching file: {str(e)}"}


def get_file_metadata(path: str) -> Dict[str, Any]:
    """
    Get metadata about a file or directory.

    Args:
        path: Path to file or directory

    Returns:
        Dictionary with metadata
    """
    try:
        path_obj = Path(path).resolve()

        if not path_obj.exists():
            return {"error": f"Path does not exist: {path}"}

        stat = path_obj.stat()

        return {
            "path": str(path_obj),
            "name": path_obj.name,
            "type": "file" if path_obj.is_file() else "directory",
            "size": stat.st_size,
            "created": datetime.fromtimestamp(stat.st_ctime).isoformat(),
            "modified": datetime.fromtimestamp(stat.st_mtime).isoformat(),
            "extension": path_obj.suffix if path_obj.is_file() else None
        }

    except Exception as e:
        return {"error": f"Error getting metadata: {str(e)}"}


def move_file(source: str, destination: str) -> Dict[str, Any]:
    """
    Move a file or directory to a new location.

    Args:
        source: Source path
        destination: Destination path

    Returns:
        Dictionary with operation result
    """
    try:
        source_path = Path(source).resolve()
        dest_path = Path(destination).resolve()

        if not source_path.exists():
            return {"error": f"Source does not exist: {source}"}

        if dest_path.exists():
            return {"error": f"Destination already exists: {destination}"}

        shutil.move(str(source_path), str(dest_path))

        return {
            "success": True,
            "source": str(source_path),
            "destination": str(dest_path),
            "message": f"Moved {source_path.name} to {dest_path}"
        }

    except Exception as e:
        return {"error": f"Error moving file: {str(e)}"}


def rename_file(path: str, new_name: str) -> Dict[str, Any]:
    """
    Rename a file or directory.

    Args:
        path: Path to file or directory to rename
        new_name: New name (just the name, not full path)

    Returns:
        Dictionary with operation result
    """
    try:
        old_path = Path(path).resolve()

        if not old_path.exists():
            return {"error": f"Path does not exist: {path}"}

        new_path = old_path.parent / new_name

        if new_path.exists():
            return {"error": f"A file with name '{new_name}' already exists"}

        old_path.rename(new_path)

        return {
            "success": True,
            "old_path": str(old_path),
            "new_path": str(new_path),
            "message": f"Renamed '{old_path.name}' to '{new_name}'"
        }

    except Exception as e:
        return {"error": f"Error renaming: {str(e)}"}


def delete_file(path: str, confirm: bool = False) -> Dict[str, Any]:
    """
    Delete a file or directory.

    Args:
        path: Path to delete
        confirm: Must be True to actually delete (safety feature)

    Returns:
        Dictionary with operation result
    """
    if not confirm:
        return {
            "error": "Deletion requires confirmation. Set confirm=True to proceed.",
            "path": path
        }

    try:
        path_obj = Path(path).resolve()

        if not path_obj.exists():
            return {"error": f"Path does not exist: {path}"}

        if path_obj.is_file():
            path_obj.unlink()
            item_type = "file"
        elif path_obj.is_dir():
            shutil.rmtree(path_obj)
            item_type = "directory"
        else:
            return {"error": f"Unknown path type: {path}"}

        return {
            "success": True,
            "path": str(path_obj),
            "type": item_type,
            "message": f"Deleted {item_type}: {path_obj.name}"
        }

    except Exception as e:
        return {"error": f"Error deleting: {str(e)}"}


def create_folder(path: str) -> Dict[str, Any]:
    """
    Create a new directory.

    Args:
        path: Path of directory to create

    Returns:
        Dictionary with operation result
    """
    try:
        dir_path = Path(path).resolve()

        if dir_path.exists():
            return {"error": f"Path already exists: {path}"}

        dir_path.mkdir(parents=True, exist_ok=False)

        return {
            "success": True,
            "path": str(dir_path),
            "message": f"Created directory: {dir_path.name}"
        }

    except Exception as e:
        return {"error": f"Error creating directory: {str(e)}"}


# OpenAI function schemas for these tools
FILE_TOOLS_SCHEMAS = [
    {
        "name": "list_directory",
        "description": "List all files and directories in a specified path",
        "parameters": {
            "type": "object",
            "properties": {
                "path": {
                    "type": "string",
                    "description": "Directory path to list"
                }
            },
            "required": ["path"]
        }
    },
    {
        "name": "read_file",
        "description": "Read the contents of a text file",
        "parameters": {
            "type": "object",
            "properties": {
                "path": {
                    "type": "string",
                    "description": "Path to the file to read"
                },
                "max_chars": {
                    "type": "integer",
                    "description": "Maximum characters to read (default: 5000)"
                }
            },
            "required": ["path"]
        }
    },
    {
        "name": "search_in_file",
        "description": "Search for specific text within a file",
        "parameters": {
            "type": "object",
            "properties": {
                "path": {
                    "type": "string",
                    "description": "Path to the file to search"
                },
                "query": {
                    "type": "string",
                    "description": "Text to search for"
                },
                "case_sensitive": {
                    "type": "boolean",
                    "description": "Whether search should be case-sensitive (default: false)"
                }
            },
            "required": ["path", "query"]
        }
    },
    {
        "name": "get_file_metadata",
        "description": "Get metadata about a file (size, dates, type, etc.)",
        "parameters": {
            "type": "object",
            "properties": {
                "path": {
                    "type": "string",
                    "description": "Path to the file or directory"
                }
            },
            "required": ["path"]
        }
    },
    {
        "name": "move_file",
        "description": "Move a file or directory to a new location",
        "parameters": {
            "type": "object",
            "properties": {
                "source": {
                    "type": "string",
                    "description": "Source path"
                },
                "destination": {
                    "type": "string",
                    "description": "Destination path"
                }
            },
            "required": ["source", "destination"]
        }
    },
    {
        "name": "rename_file",
        "description": "Rename a file or directory",
        "parameters": {
            "type": "object",
            "properties": {
                "path": {
                    "type": "string",
                    "description": "Path to file or directory to rename"
                },
                "new_name": {
                    "type": "string",
                    "description": "New name (just the name, not full path)"
                }
            },
            "required": ["path", "new_name"]
        }
    },
    {
        "name": "delete_file",
        "description": "Delete a file or directory (requires confirmation)",
        "parameters": {
            "type": "object",
            "properties": {
                "path": {
                    "type": "string",
                    "description": "Path to delete"
                },
                "confirm": {
                    "type": "boolean",
                    "description": "Must be true to confirm deletion"
                }
            },
            "required": ["path", "confirm"]
        }
    },
    {
        "name": "create_folder",
        "description": "Create a new directory",
        "parameters": {
            "type": "object",
            "properties": {
                "path": {
                    "type": "string",
                    "description": "Path of directory to create"
                }
            },
            "required": ["path"]
        }
    }
]
