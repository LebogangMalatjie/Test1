"""
Core Application Logic
"""

import threading
import logging
import time
from typing import Dict, Any, Optional
from pathlib import Path

from ..monitors.ide_monitor import IDEMonitor
from ..monitors.file_monitor import FileMonitor
from ..monitors.github_monitor import GitHubMonitor
from ..ai.behavioral_engine import BehavioralTrustEngine
from ..ai.malware_scanner import MalwareScanner
from ..scanners.supply_chain import SupplyChainScanner
from ..database.audit_log import AuditDatabase
from .response_handler import ResponseHandler
from .config import Config

class SentinelApplication:
    """Main application class coordinating all security layers"""
    
    def __init__(self, config: Config):
        self.config = config
        self.logger = logging.getLogger(__name__)
        self.running = False
        
        # Initialize components
        self.database = AuditDatabase(config.database_path)
        self.behavioral_engine = BehavioralTrustEngine(config)
        self.malware_scanner = MalwareScanner(config)
        self.supply_chain_scanner = SupplyChainScanner(config)
        self.response_handler = ResponseHandler(config)
        
        # Initialize monitors
        self.ide_monitor = IDEMonitor(config, self)
        self.file_monitor = FileMonitor(config, self)
        self.github_monitor = GitHubMonitor(config, self)
        
        # Monitoring threads
        self.monitor_threads = []
        
    def start_monitoring(self):
        """Start all monitoring services"""
        self.running = True
        self.logger.info("Starting SentinelDev monitoring services")
        
        # Start monitors
        self.ide_monitor.start()
        self.file_monitor.start()
        self.github_monitor.start()
        
        # Start AI monitoring thread
        ai_thread = threading.Thread(target=self._ai_monitoring_loop, daemon=True)
        ai_thread.start()
        self.monitor_threads.append(ai_thread)
        
        # Start health check thread
        health_thread = threading.Thread(target=self._health_check_loop, daemon=True)
        health_thread.start()
        self.monitor_threads.append(health_thread)
        
    def stop_monitoring(self):
        """Stop all monitoring services"""
        self.running = False
        self.logger.info("Stopping SentinelDev monitoring services")
        
        self.ide_monitor.stop()
        self.file_monitor.stop()
        self.github_monitor.stop()
        
    def _ai_monitoring_loop(self):
        """Continuous AI monitoring thread"""
        while self.running:
            try:
                # Collect system metrics
                metrics = self._collect_system_metrics()
                
                # Run behavioral analysis
                anomalies = self.behavioral_engine.analyze_behavior(metrics)
                
                # Check for threats
                if anomalies:
                    for anomaly in anomalies:
                        self._handle_anomaly(anomaly)
                
                time.sleep(self.config.monitor_interval)
            except Exception as e:
                self.logger.error(f"AI monitoring error: {e}")
                
    def _health_check_loop(self):
        """Health check monitoring thread"""
        while self.running:
            try:
                # Check component health
                health_status = {
                    "ide_monitor": self.ide_monitor.is_healthy(),
                    "file_monitor": self.file_monitor.is_healthy(),
                    "github_monitor": self.github_monitor.is_healthy(),
                    "ai_engine": self.behavioral_engine.is_healthy(),
                    "database": self.database.is_healthy()
                }
                
                # Log health status
                self.database.log_health_status(health_status)
                
                time.sleep(60)  # Check every minute
            except Exception as e:
                self.logger.error(f"Health check error: {e}")
                
    def _collect_system_metrics(self) -> Dict[str, Any]:
        """Collect system metrics for AI analysis"""
        import psutil
        
        metrics = {
            "cpu_percent": psutil.cpu_percent(interval=1),
            "memory_percent": psutil.virtual_memory().percent,
            "disk_io": psutil.disk_io_counters(),
            "network_io": psutil.net_io_counters(),
            "processes": []
        }
        
        # Collect process information
        for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent']):
            try:
                metrics["processes"].append(proc.info)
            except:
                continue
                
        return metrics
        
    def _handle_anomaly(self, anomaly: Dict[str, Any]):
        """Handle detected anomalies"""
        self.logger.warning(f"Anomaly detected: {anomaly}")
        
        # Log to database
        self.database.log_anomaly(anomaly)
        
        # Determine risk level
        risk_score = anomaly.get("risk_score", 0)
        
        if risk_score > 0.8:
            # High risk - take action
            self.response_handler.handle_high_risk_threat(anomaly)
        elif risk_score > 0.5:
            # Medium risk - alert only
            self.response_handler.handle_medium_risk_threat(anomaly)
        else:
            # Low risk - log only
            self.response_handler.handle_low_risk_threat(anomaly)
            
    def verify_face_auth(self, user_id: str) -> bool:
        """Verify user via facial recognition"""
        from ..ai.face_authenticator import FaceAuthenticator
        
        auth = FaceAuthenticator()
        return auth.verify_identity(user_id)
        
    def scan_repository(self, repo_path: str) -> Dict[str, Any]:
        """Scan repository for malicious code"""
        return self.malware_scanner.scan_repository(repo_path)
        
    def get_ai_performance_metrics(self) -> Dict[str, Any]:
        """Get AI performance metrics"""
        return {
            "detection_accuracy": self.behavioral_engine.get_accuracy(),
            "precision": self.behavioral_engine.get_precision(),
            "recall": self.behavioral_engine.get_recall(),
            "false_positive_rate": self.behavioral_engine.get_fpr(),
            "false_negative_rate": self.behavioral_engine.get_fnr(),
            "response_time": self.behavioral_engine.get_avg_response_time(),
            "threat_detection_rate": self.behavioral_engine.get_threat_detection_rate(),
            "system_efficiency": self.behavioral_engine.get_efficiency()
        }
