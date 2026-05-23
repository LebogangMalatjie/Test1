#!/usr/bin/env python3
"""
SentinelDev Setup and Build Script
"""

import subprocess
import sys
import os
import platform

def install_dependencies():
    """Install required dependencies"""
    print("Installing dependencies...")
    
    dependencies = [
        "fastapi",
        "uvicorn",
        "customtkinter",
        "psutil",
        "watchdog",
        "PyGithub",
        "scikit-learn",
        "numpy",
        "pandas",
        "docker",
        "sqlalchemy",
        "opencv-python",
        "pillow",
        "python-dotenv",
        "requests",
        "aiofiles",
        "schedule",
        "cryptography",
        "pyinstaller",
        "joblib",
        "matplotlib"
    ]
    
    for dep in dependencies:
        print(f"Installing {dep}...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", dep])
        
    print("All dependencies installed!")

def build_executable():
    """Build Windows executable using PyInstaller"""
    print("Building SentinelDev executable...")
    
    # PyInstaller configuration
    pyinstaller_args = [
        "pyinstaller",
        "--name=SentinelDev",
        "--onefile",
        "--windowed",
        "--icon=NONE",
        "--add-data=sentinel;sentinel",
        "--hidden-import=customtkinter",
        "--hidden-import=sklearn",
        "--hidden-import=cv2",
        "--hidden-import=PIL",
        "--collect-all=customtkinter",
        "main.py"
    ]
    
    try:
        subprocess.check_call(pyinstaller_args)
        print("Executable built successfully!")
        print("Location: ./dist/SentinelDev.exe")
    except subprocess.CalledProcessError as e:
        print(f"Error building executable: {e}")
        sys.exit(1)

def main():
    """Main setup function"""
    print("=" * 50)
    print("SentinelDev Setup and Build Script")
    print("=" * 50)
    
    # Check Python version
    if sys.version_info < (3, 11):
        print("Error: Python 3.11 or higher is required")
        sys.exit(1)
        
    # Create .env file if it doesn't exist
    if not os.path.exists(".env"):
        with open(".env", "w") as f:
            f.write("""# GitHub Configuration
GITHUB_TOKEN=your_github_token_here
GITHUB_WEBHOOK_SECRET=your_webhook_secret_here

# AI Configuration
AI_MODEL_PATH=./models
AI_CONFIDENCE_THRESHOLD=0.85

# Security Configuration
MAX_FAILED_FACE_AUTH=3
FACE_AUTH_TIMEOUT=30

# Monitoring Configuration
MONITOR_INTERVAL=5
SCAN_INTERVAL=60

# Docker Configuration
DOCKER_IMAGE=python:3.11-slim
DOCKER_TIMEOUT=30

# Database Configuration
DATABASE_PATH=./sentinel.db

# API Configuration
API_HOST=127.0.0.1
API_PORT=8000

# Response Actions
AUTO_SUSPEND_PROCESSES=True
AUTO_REVOKE_TOKENS=True
""")
        print("Created .env template file - please configure with your settings")
        
    # Install dependencies
    install_dependencies()
    
    # Build executable
    if platform.system() == "Windows":
        build_executable()
    else:
        print("Note: Executable building is only supported on Windows")
        print("You can still run SentinelDev with: python main.py")
        
    print("\n" + "=" * 50)
    print("Setup Complete!")
    print("=" * 50)
    print("\nTo run SentinelDev:")
    print("1. Configure .env file with your GitHub token")
    print("2. Run: python main.py")
    print("3. Or run: ./dist/SentinelDev.exe (Windows)")

if __name__ == "__main__":
    main()
