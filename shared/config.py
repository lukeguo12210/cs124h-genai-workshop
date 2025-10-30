"""
Configuration Management Module
Handles environment variables, API keys, and workshop settings.
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class Config:
    """Configuration class for workshop settings."""

    # Project paths
    PROJECT_ROOT = Path(__file__).parent.parent
    SAMPLE_FILES_DIR = PROJECT_ROOT / "sample_files"
    AGENT_STATE_DIR = PROJECT_ROOT / "agent_states"

    # OpenAI Configuration
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
    OPENAI_BASE_URL = os.getenv("OPENAI_BASE_URL", None)  # None = use default OpenAI
    OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-3.5-turbo")
    MAX_TOKENS = int(os.getenv("MAX_TOKENS", "1000"))
    TEMPERATURE = float(os.getenv("TEMPERATURE", "0.7"))

    # Agent Configuration
    DEFAULT_WORKING_DIRECTORY = os.getenv(
        "DEFAULT_WORKING_DIRECTORY",
        str(SAMPLE_FILES_DIR)
    )

    # Workshop State
    CURRENT_MODULE = int(os.getenv("CURRENT_MODULE", "2"))

    @classmethod
    def validate(cls):
        """Validate that all required configuration is present."""
        if not cls.OPENAI_API_KEY:
            raise ValueError(
                "OPENAI_API_KEY not found in environment. "
                "Please create a .env file based on .env.example"
            )

        if not Path(cls.DEFAULT_WORKING_DIRECTORY).exists():
            print(f"Warning: Working directory {cls.DEFAULT_WORKING_DIRECTORY} does not exist.")

    @classmethod
    def ensure_directories(cls):
        """Ensure required directories exist."""
        cls.SAMPLE_FILES_DIR.mkdir(exist_ok=True)
        cls.AGENT_STATE_DIR.mkdir(exist_ok=True)


# Validate configuration on import (optional - can be called manually)
# Config.validate()
# Config.ensure_directories()
