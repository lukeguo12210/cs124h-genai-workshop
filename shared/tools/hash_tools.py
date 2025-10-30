"""
Hash Tools Module
Provides file hashing and duplicate detection capabilities.
"""

import hashlib
from pathlib import Path
from typing import Dict, List, Any
from collections import defaultdict
import difflib


def calculate_file_hash(path: str, algorithm: str = "md5") -> Dict[str, Any]:
    """
    Calculate hash of a file.

    Args:
        path: Path to file
        algorithm: Hash algorithm to use ('md5', 'sha1', 'sha256')

    Returns:
        Dictionary with hash value
    """
    try:
        file_path = Path(path).resolve()

        if not file_path.exists():
            return {"error": f"File does not exist: {path}"}

        if not file_path.is_file():
            return {"error": f"Path is not a file: {path}"}

        # Select hash algorithm
        if algorithm == "md5":
            hasher = hashlib.md5()
        elif algorithm == "sha1":
            hasher = hashlib.sha1()
        elif algorithm == "sha256":
            hasher = hashlib.sha256()
        else:
            return {"error": f"Unsupported algorithm: {algorithm}"}

        # Read file in chunks to handle large files
        with open(file_path, "rb") as f:
            for chunk in iter(lambda: f.read(4096), b""):
                hasher.update(chunk)

        return {
            "path": str(file_path),
            "algorithm": algorithm,
            "hash": hasher.hexdigest(),
            "size": file_path.stat().st_size
        }

    except Exception as e:
        return {"error": f"Error calculating hash: {str(e)}"}


def compare_files(path1: str, path2: str) -> Dict[str, Any]:
    """
    Compare two files to check if they are identical.

    Args:
        path1: First file path
        path2: Second file path

    Returns:
        Dictionary with comparison results
    """
    try:
        file1 = Path(path1).resolve()
        file2 = Path(path2).resolve()

        if not file1.exists():
            return {"error": f"File does not exist: {path1}"}
        if not file2.exists():
            return {"error": f"File does not exist: {path2}"}

        # Quick size check
        size1 = file1.stat().st_size
        size2 = file2.stat().st_size

        if size1 != size2:
            return {
                "identical": False,
                "file1": str(file1),
                "file2": str(file2),
                "reason": "Different file sizes",
                "size1": size1,
                "size2": size2
            }

        # Calculate hashes
        hash1 = calculate_file_hash(str(file1))
        hash2 = calculate_file_hash(str(file2))

        if "error" in hash1 or "error" in hash2:
            return {"error": "Error calculating file hashes"}

        identical = hash1["hash"] == hash2["hash"]

        return {
            "identical": identical,
            "file1": str(file1),
            "file2": str(file2),
            "size": size1,
            "hash1": hash1["hash"],
            "hash2": hash2["hash"]
        }

    except Exception as e:
        return {"error": f"Error comparing files: {str(e)}"}


def find_duplicates_in_folder(directory: str, recursive: bool = True) -> Dict[str, Any]:
    """
    Find all duplicate files in a directory.

    Args:
        directory: Directory to search
        recursive: Whether to search subdirectories (default: True)

    Returns:
        Dictionary with groups of duplicate files
    """
    try:
        dir_path = Path(directory).resolve()

        if not dir_path.exists() or not dir_path.is_dir():
            return {"error": f"Invalid directory: {directory}"}

        # Dictionary to store hash -> list of files
        hash_map = defaultdict(list)

        # Find all files
        pattern = "**/*" if recursive else "*"
        for file_path in dir_path.glob(pattern):
            if not file_path.is_file():
                continue

            # Calculate hash
            hash_result = calculate_file_hash(str(file_path))
            if "error" not in hash_result:
                hash_map[hash_result["hash"]].append({
                    "path": str(file_path),
                    "relative_path": str(file_path.relative_to(dir_path)),
                    "size": hash_result["size"]
                })

        # Find duplicates (hashes with multiple files)
        duplicate_groups = []
        total_duplicates = 0
        wasted_space = 0

        for file_hash, files in hash_map.items():
            if len(files) > 1:
                # Calculate wasted space (all copies except one)
                file_size = files[0]["size"]
                wasted = file_size * (len(files) - 1)

                duplicate_groups.append({
                    "hash": file_hash,
                    "files": files,
                    "count": len(files),
                    "size": file_size,
                    "wasted_space": wasted
                })

                total_duplicates += len(files) - 1
                wasted_space += wasted

        # Sort by wasted space (most wasteful first)
        duplicate_groups.sort(key=lambda x: x["wasted_space"], reverse=True)

        return {
            "directory": str(dir_path),
            "duplicate_groups": duplicate_groups,
            "total_duplicate_files": total_duplicates,
            "total_wasted_space": wasted_space,
            "total_groups": len(duplicate_groups)
        }

    except Exception as e:
        return {"error": f"Error finding duplicates: {str(e)}"}


def calculate_similarity_score(path1: str, path2: str) -> Dict[str, Any]:
    """
    Calculate similarity score between two text files (fuzzy matching).

    Args:
        path1: First file path
        path2: Second file path

    Returns:
        Dictionary with similarity score (0.0 to 1.0)
    """
    try:
        file1 = Path(path1).resolve()
        file2 = Path(path2).resolve()

        if not file1.exists():
            return {"error": f"File does not exist: {path1}"}
        if not file2.exists():
            return {"error": f"File does not exist: {path2}"}

        # Read file contents
        try:
            with open(file1, "r", encoding="utf-8") as f:
                content1 = f.read()
            with open(file2, "r", encoding="utf-8") as f:
                content2 = f.read()
        except UnicodeDecodeError:
            return {"error": "Files are not text files"}

        # Calculate similarity using difflib
        similarity = difflib.SequenceMatcher(None, content1, content2).ratio()

        return {
            "file1": str(file1),
            "file2": str(file2),
            "similarity_score": round(similarity, 4),
            "percentage": f"{round(similarity * 100, 2)}%",
            "size1": len(content1),
            "size2": len(content2)
        }

    except Exception as e:
        return {"error": f"Error calculating similarity: {str(e)}"}


def find_similar_files(
    directory: str,
    threshold: float = 0.8,
    recursive: bool = True
) -> Dict[str, Any]:
    """
    Find files with similar content (fuzzy duplicate detection).

    Args:
        directory: Directory to search
        threshold: Similarity threshold (0.0 to 1.0, default: 0.8)
        recursive: Whether to search subdirectories

    Returns:
        Dictionary with pairs of similar files
    """
    try:
        dir_path = Path(directory).resolve()

        if not dir_path.exists() or not dir_path.is_dir():
            return {"error": f"Invalid directory: {directory}"}

        # Find all text files
        text_extensions = ['.txt', '.md', '.py', '.js', '.json', '.yaml', '.yml', '.csv']
        files = []

        pattern = "**/*" if recursive else "*"
        for file_path in dir_path.glob(pattern):
            if file_path.is_file() and file_path.suffix in text_extensions:
                try:
                    with open(file_path, "r", encoding="utf-8") as f:
                        content = f.read()
                    files.append({
                        "path": file_path,
                        "content": content
                    })
                except (UnicodeDecodeError, PermissionError):
                    continue

        # Compare all pairs
        similar_pairs = []

        for i in range(len(files)):
            for j in range(i + 1, len(files)):
                file1 = files[i]
                file2 = files[j]

                similarity = difflib.SequenceMatcher(
                    None,
                    file1["content"],
                    file2["content"]
                ).ratio()

                if similarity >= threshold:
                    similar_pairs.append({
                        "file1": str(file1["path"]),
                        "file2": str(file2["path"]),
                        "similarity_score": round(similarity, 4),
                        "percentage": f"{round(similarity * 100, 2)}%"
                    })

        # Sort by similarity (most similar first)
        similar_pairs.sort(key=lambda x: x["similarity_score"], reverse=True)

        return {
            "directory": str(dir_path),
            "threshold": threshold,
            "similar_pairs": similar_pairs,
            "total_pairs": len(similar_pairs),
            "files_analyzed": len(files)
        }

    except Exception as e:
        return {"error": f"Error finding similar files: {str(e)}"}


# OpenAI function schemas
HASH_TOOLS_SCHEMAS = [
    {
        "name": "calculate_file_hash",
        "description": "Calculate hash (MD5, SHA1, or SHA256) of a file",
        "parameters": {
            "type": "object",
            "properties": {
                "path": {
                    "type": "string",
                    "description": "Path to file"
                },
                "algorithm": {
                    "type": "string",
                    "enum": ["md5", "sha1", "sha256"],
                    "description": "Hash algorithm to use (default: md5)"
                }
            },
            "required": ["path"]
        }
    },
    {
        "name": "compare_files",
        "description": "Compare two files to check if they are identical",
        "parameters": {
            "type": "object",
            "properties": {
                "path1": {
                    "type": "string",
                    "description": "First file path"
                },
                "path2": {
                    "type": "string",
                    "description": "Second file path"
                }
            },
            "required": ["path1", "path2"]
        }
    },
    {
        "name": "find_duplicates_in_folder",
        "description": "Find all duplicate files in a directory based on file hash",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory to search"
                },
                "recursive": {
                    "type": "boolean",
                    "description": "Whether to search subdirectories (default: true)"
                }
            },
            "required": ["directory"]
        }
    },
    {
        "name": "calculate_similarity_score",
        "description": "Calculate similarity score between two text files (0.0 to 1.0)",
        "parameters": {
            "type": "object",
            "properties": {
                "path1": {
                    "type": "string",
                    "description": "First file path"
                },
                "path2": {
                    "type": "string",
                    "description": "Second file path"
                }
            },
            "required": ["path1", "path2"]
        }
    },
    {
        "name": "find_similar_files",
        "description": "Find files with similar content (fuzzy duplicate detection)",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory to search"
                },
                "threshold": {
                    "type": "number",
                    "description": "Similarity threshold (0.0 to 1.0, default: 0.8)"
                },
                "recursive": {
                    "type": "boolean",
                    "description": "Whether to search subdirectories"
                }
            },
            "required": ["directory"]
        }
    }
]
