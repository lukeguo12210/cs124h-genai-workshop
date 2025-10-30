"""
Search Tools Module
Provides search capabilities: web search and content search across files.
"""

import os
from pathlib import Path
from typing import Dict, List, Any
import requests
from bs4 import BeautifulSoup


def web_search(query: str, num_results: int = 5) -> Dict[str, Any]:
    """
    Perform a web search using DuckDuckGo.

    Args:
        query: Search query
        num_results: Number of results to return (default: 5)

    Returns:
        Dictionary with search results
    """
    try:
        # Using DuckDuckGo HTML version (no API key needed)
        url = "https://html.duckduckgo.com/html/"
        params = {"q": query}
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        }

        response = requests.post(url, data=params, headers=headers, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")
        results = []

        # Parse search results
        for result_div in soup.find_all("div", class_="result")[:num_results]:
            title_elem = result_div.find("a", class_="result__a")
            snippet_elem = result_div.find("a", class_="result__snippet")

            if title_elem:
                title = title_elem.get_text(strip=True)
                url = title_elem.get("href", "")
                snippet = snippet_elem.get_text(strip=True) if snippet_elem else ""

                results.append({
                    "title": title,
                    "url": url,
                    "snippet": snippet
                })

        return {
            "query": query,
            "results": results,
            "total_results": len(results)
        }

    except Exception as e:
        return {"error": f"Web search error: {str(e)}"}


def search_files_by_content(
    directory: str,
    query: str,
    file_extensions: List[str] = None,
    case_sensitive: bool = False
) -> Dict[str, Any]:
    """
    Search for files containing specific text in a directory.

    Args:
        directory: Directory to search in
        query: Text to search for
        file_extensions: List of file extensions to search (e.g., ['.txt', '.md'])
        case_sensitive: Whether search should be case-sensitive

    Returns:
        Dictionary with matching files and line numbers
    """
    try:
        dir_path = Path(directory).resolve()

        if not dir_path.exists() or not dir_path.is_dir():
            return {"error": f"Invalid directory: {directory}"}

        matches = []

        # Default to text file extensions if none specified
        if file_extensions is None:
            file_extensions = ['.txt', '.md', '.py', '.js', '.json', '.yaml', '.yml', '.csv']

        # Recursively search files
        for file_path in dir_path.rglob("*"):
            if not file_path.is_file():
                continue

            # Check file extension
            if file_extensions and file_path.suffix not in file_extensions:
                continue

            try:
                with open(file_path, "r", encoding="utf-8") as f:
                    file_matches = []
                    for line_num, line in enumerate(f, 1):
                        search_line = line if case_sensitive else line.lower()
                        search_query = query if case_sensitive else query.lower()

                        if search_query in search_line:
                            file_matches.append({
                                "line_number": line_num,
                                "content": line.strip()
                            })

                    if file_matches:
                        matches.append({
                            "file": str(file_path),
                            "relative_path": str(file_path.relative_to(dir_path)),
                            "matches": file_matches,
                            "match_count": len(file_matches)
                        })

            except (UnicodeDecodeError, PermissionError):
                # Skip binary files or files we can't read
                continue

        return {
            "directory": str(dir_path),
            "query": query,
            "files_matched": len(matches),
            "matches": matches
        }

    except Exception as e:
        return {"error": f"Error searching files: {str(e)}"}


def extract_metadata_from_text(text: str) -> Dict[str, Any]:
    """
    Extract basic metadata from text content.

    Args:
        text: Text to analyze

    Returns:
        Dictionary with metadata (word count, line count, etc.)
    """
    try:
        lines = text.split("\n")
        words = text.split()

        return {
            "character_count": len(text),
            "word_count": len(words),
            "line_count": len(lines),
            "average_line_length": len(text) / len(lines) if lines else 0,
            "average_word_length": sum(len(word) for word in words) / len(words) if words else 0
        }

    except Exception as e:
        return {"error": f"Error extracting metadata: {str(e)}"}


# OpenAI function schemas
SEARCH_TOOLS_SCHEMAS = [
    {
        "name": "web_search",
        "description": "Search the web for information using DuckDuckGo",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "Search query"
                },
                "num_results": {
                    "type": "integer",
                    "description": "Number of results to return (default: 5)"
                }
            },
            "required": ["query"]
        }
    },
    {
        "name": "search_files_by_content",
        "description": "Search for files containing specific text in a directory",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory to search in"
                },
                "query": {
                    "type": "string",
                    "description": "Text to search for"
                },
                "file_extensions": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "List of file extensions to search (e.g., ['.txt', '.md'])"
                },
                "case_sensitive": {
                    "type": "boolean",
                    "description": "Whether search should be case-sensitive"
                }
            },
            "required": ["directory", "query"]
        }
    }
]
