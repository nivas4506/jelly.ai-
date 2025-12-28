"""
Configuration settings for the AI Agent
"""

import os
from typing import Optional


class Config:
    """Configuration class for AI Agent settings"""
    
    # Agent Settings
    AGENT_NAME: str = "jelly"
    MODEL: str = "gpt-4"
    
    # API Keys (load from environment variables for security)
    OPENAI_API_KEY: Optional[str] = os.getenv("OPENAI_API_KEY")
    ANTHROPIC_API_KEY: Optional[str] = os.getenv("ANTHROPIC_API_KEY")
    
    # File Settings
    NOTES_FILE: str = "notes.txt"
    HISTORY_FILE: str = "conversation_history.json"
    
    # Agent Behavior
    MAX_HISTORY_LENGTH: int = 100
    SAVE_HISTORY: bool = True
    
    # Tool Settings
    ENABLE_WEB_SEARCH: bool = True
    ENABLE_FILE_OPERATIONS: bool = True
    ENABLE_CALCULATIONS: bool = True
    
    @classmethod
    def from_env(cls):
        """Load configuration from environment variables"""
        # Add logic to override defaults with environment variables
        pass


# Global config instance
config = Config()
