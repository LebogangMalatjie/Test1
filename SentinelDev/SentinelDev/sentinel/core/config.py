"""
Configuration Management
"""

import os
from dataclasses import dataclass
from typing import Optional, List
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

@dataclass
class Config:
    """SentinelDev configuration"""
    
    # GitHub Configuration
    github_token: Optional[str] = os.getenv("GITHUB_TOKEN")
    github_webhook_secret: Optional[str] = os.getenv("GITHUB_WEBHOOK_SECRET")
    
    # AI Configuration
    ai_model_path: str = os.getenv("AI_MODEL_PATH", "./models")
    ai_confidence_threshold: float = float(os.getenv("AI_CONFIDENCE_THRESHOLD", "0.85"))
    
    # Security Configuration
    max_failed_face_auth: int = int(os.getenv("MAX_FAILED_FACE_AUTH", "3"))
    face_auth_timeout: int = int(os.getenv("FACE_AUTH_TIMEOUT", "30"))
    
    # Monitoring Configuration
    monitor_interval: int = int(os.getenv("MONITOR_INTERVAL", "5"))
    scan_interval: int = int(os.getenv("SCAN_INTERVAL", "60"))
    
    # Docker Configuration
    docker_image: str = os.getenv("DOCKER_IMAGE", "python:3.11-slim")
    docker_timeout: int = int(os.getenv("DOCKER_TIMEOUT", "30"))
    
    # Database Configuration
    database_path: str = os.getenv("DATABASE_PATH", "./sentinel.db")
    
    # API Configuration
    api_host: str = os.getenv("API_HOST", "127.0.0.1")
    api_port: int = int(os.getenv("API_PORT", "8000"))
    
    # Response Actions
    auto_suspend_processes: bool = os.getenv("AUTO_SUSPEND_PROCESSES", "True").lower() == "true"
    auto_revoke_tokens: bool = os.getenv("AUTO_REVOKE_TOKENS", "True").lower() == "true"
    
    # Monitoring paths
    watched_directories: List[str] = None
    
    def __post_init__(self):
        if self.watched_directories is None:
            self.watched_directories = [
                str(Path.home() / "projects"),
                str(Path.home() / "repos")
            ]
        
        # Create necessary directories
        Path(self.ai_model_path).mkdir(exist_ok=True, parents=True)
        Path(self.database_path).parent.mkdir(exist_ok=True, parents=True)
