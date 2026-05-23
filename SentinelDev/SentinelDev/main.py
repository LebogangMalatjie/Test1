#!/usr/bin/env python3
"""
SentinelDev - AI-powered Developer Workstation and GitHub Repository Security Monitor
Main Entry Point
"""

import sys
import os
import threading
import signal
import logging
from pathlib import Path

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from sentinel.core.application import SentinelApplication
from sentinel.gui.main_window import SentinelGUI
from sentinel.core.config import Config

def setup_logging():
    """Setup logging configuration"""
    log_dir = Path("logs")
    log_dir.mkdir(exist_ok=True)
    
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_dir / "sentinel.log"),
            logging.StreamHandler()
        ]
    )

def signal_handler(signum, frame):
    """Handle shutdown signals"""
    logging.info("Received shutdown signal")
    sys.exit(0)

def main():
    """Main entry point"""
    try:
        # Setup logging
        setup_logging()
        logger = logging.getLogger(__name__)
        logger.info("Starting SentinelDev...")
        
        # Setup signal handlers
        signal.signal(signal.SIGINT, signal_handler)
        signal.signal(signal.SIGTERM, signal_handler)
        
        # Load configuration
        config = Config()
        
        # Initialize application
        app = SentinelApplication(config)
        
        # Start background monitoring threads
        app.start_monitoring()
        
        # Start GUI (runs in main thread)
        gui = SentinelGUI(app)
        gui.run()
        
    except Exception as e:
        logging.error(f"Fatal error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
