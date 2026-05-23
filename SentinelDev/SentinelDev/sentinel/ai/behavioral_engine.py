"""
AI-Driven Behavioural Trust Engine
"""

import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler
import joblib
import logging
from typing import Dict, Any, List, Optional
from datetime import datetime, timedelta
from collections import deque
import json

class BehavioralTrustEngine:
    """AI-powered behavioral analysis engine"""
    
    def __init__(self, config):
        self.config = config
        self.logger = logging.getLogger(__name__)
        
        # Initialize models
        self.isolation_forest = IsolationForest(
            contamination=0.1,
            random_state=42,
            n_estimators=100
        )
        self.scaler = StandardScaler()
        
        # Behavioral history
        self.behavior_history = deque(maxlen=10000)
        self.anomaly_history = deque(maxlen=1000)
        
        # Performance metrics
        self.metrics = {
            "detections": 0,
            "true_positives": 0,
            "false_positives": 0,
            "true_negatives": 0,
            "false_negatives": 0,
            "response_times": [],
            "threats_detected": 0
        }
        
        # Load pre-trained models if available
        self._load_models()
        
    def _load_models(self):
        """Load pre-trained AI models"""
        import os
        model_path = self.config.ai_model_path
        
        try:
            # Load Isolation Forest model
            if os.path.exists(f"{model_path}/isolation_forest.pkl"):
                self.isolation_forest = joblib.load(f"{model_path}/isolation_forest.pkl")
                self.logger.info("Loaded pre-trained Isolation Forest model")
                
            # Load scaler
            if os.path.exists(f"{model_path}/scaler.pkl"):
                self.scaler = joblib.load(f"{model_path}/scaler.pkl")
                self.logger.info("Loaded pre-trained scaler")
                
        except Exception as e:
            self.logger.warning(f"Could not load pre-trained models: {e}")
            
    def _save_models(self):
        """Save trained models"""
        import os
        model_path = self.config.ai_model_path
        
        try:
            joblib.dump(self.isolation_forest, f"{model_path}/isolation_forest.pkl")
            joblib.dump(self.scaler, f"{model_path}/scaler.pkl")
            self.logger.info("Models saved successfully")
        except Exception as e:
            self.logger.error(f"Error saving models: {e}")
            
    def train_on_data(self, training_data_path: str):
        """Train AI on provided dataset"""
        try:
            # Load training data
            data = pd.read_csv(training_data_path)
            
            # Prepare features
            features = self._extract_features(data)
            
            # Scale features
            scaled_features = self.scaler.fit_transform(features)
            
            # Train Isolation Forest
            self.isolation_forest.fit(scaled_features)
            
            # Save trained models
            self._save_models()
            
            self.logger.info(f"Training completed on {training_data_path}")
            return True
            
        except Exception as e:
            self.logger.error(f"Training error: {e}")
            return False
            
    def analyze_behavior(self, metrics: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Analyze behavior for anomalies"""
        start_time = datetime.now()
        
        try:
            # Extract behavior features
            features = self._extract_behavior_features(metrics)
            
            # Add to history
            self.behavior_history.append(features)
            
            # Only analyze after collecting enough data
            if len(self.behavior_history) < 50:
                return []
                
            # Prepare data for analysis
            recent_data = np.array(list(self.behavior_history)[-100:])
            scaled_data = self.scaler.transform(recent_data)
            
            # Detect anomalies
            predictions = self.isolation_forest.predict(scaled_data)
            anomalies = []
            
            for i, pred in enumerate(predictions):
                if pred == -1:  # Anomaly detected
                    anomaly_score = self._calculate_anomaly_score(recent_data[i])
                    
                    anomaly = {
                        "timestamp": datetime.now().isoformat(),
                        "type": "behavioral_anomaly",
                        "risk_score": anomaly_score,
                        "features": recent_data[i].tolist(),
                        "index": i
                    }
                    
                    anomalies.append(anomaly)
                    self.anomaly_history.append(anomaly)
                    self.metrics["detections"] += 1
                    
            # Calculate response time
            response_time = (datetime.now() - start_time).total_seconds()
            self.metrics["response_times"].append(response_time)
            
            return anomalies
            
        except Exception as e:
            self.logger.error(f"Behavior analysis error: {e}")
            return []
            
    def _extract_behavior_features(self, metrics: Dict[str, Any]) -> np.ndarray:
        """Extract numerical features from behavior metrics"""
        features = []
        
        # CPU features
        features.append(metrics.get("cpu_percent", 0))
        
        # Memory features
        features.append(metrics.get("memory_percent", 0))
        
        # Process features
        processes = metrics.get("processes", [])
        features.append(len(processes))
        features.append(sum(p.get("cpu_percent", 0) for p in processes))
        features.append(sum(p.get("memory_percent", 0) for p in processes))
        
        # Network features
        network = metrics.get("network_io", {})
        if hasattr(network, 'bytes_sent'):
            features.append(network.bytes_sent)
            features.append(network.bytes_recv)
        else:
            features.extend([0, 0])
            
        return np.array(features)
        
    def _extract_features(self, data: pd.DataFrame) -> np.ndarray:
        """Extract features from training data"""
        # Implement feature extraction based on training data structure
        numeric_columns = data.select_dtypes(include=[np.number]).columns
        return data[numeric_columns].values
        
    def _calculate_anomaly_score(self, features: np.ndarray) -> float:
        """Calculate anomaly risk score"""
        # Simple scoring based on feature deviations
        deviation = np.abs(features - np.mean(features)) / (np.std(features) + 1e-6)
        score = np.mean(deviation)
        return min(score, 1.0)
        
    def get_accuracy(self) -> float:
        """Calculate detection accuracy"""
        total = self.metrics["true_positives"] + self.metrics["true_negatives"] +                 self.metrics["false_positives"] + self.metrics["false_negatives"]
        if total == 0:
            return 0.0
        return (self.metrics["true_positives"] + self.metrics["true_negatives"]) / total
        
    def get_precision(self) -> float:
        """Calculate precision"""
        if self.metrics["true_positives"] + self.metrics["false_positives"] == 0:
            return 0.0
        return self.metrics["true_positives"] / (self.metrics["true_positives"] + self.metrics["false_positives"])
        
    def get_recall(self) -> float:
        """Calculate recall"""
        if self.metrics["true_positives"] + self.metrics["false_negatives"] == 0:
            return 0.0
        return self.metrics["true_positives"] / (self.metrics["true_positives"] + self.metrics["false_negatives"])
        
    def get_fpr(self) -> float:
        """Calculate false positive rate"""
        if self.metrics["false_positives"] + self.metrics["true_negatives"] == 0:
            return 0.0
        return self.metrics["false_positives"] / (self.metrics["false_positives"] + self.metrics["true_negatives"])
        
    def get_fnr(self) -> float:
        """Calculate false negative rate"""
        if self.metrics["false_negatives"] + self.metrics["true_positives"] == 0:
            return 0.0
        return self.metrics["false_negatives"] / (self.metrics["false_negatives"] + self.metrics["true_positives"])
        
    def get_avg_response_time(self) -> float:
        """Get average response time"""
        if not self.metrics["response_times"]:
            return 0.0
        return np.mean(self.metrics["response_times"])
        
    def get_threat_detection_rate(self) -> float:
        """Get threat detection rate"""
        if self.metrics["detections"] == 0:
            return 0.0
        return self.metrics["threats_detected"] / self.metrics["detections"]
        
    def get_efficiency(self) -> float:
        """Get system efficiency score"""
        avg_response = self.get_avg_response_time()
        if avg_response == 0:
            return 1.0
        return min(1.0, 0.5 / avg_response)
        
    def is_healthy(self) -> bool:
        """Check if AI engine is healthy"""
        return len(self.behavior_history) > 0
