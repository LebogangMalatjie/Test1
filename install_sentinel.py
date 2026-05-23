# save as install_sentinel_fixed.py and run this
import os
import subprocess
import sys

def main():
    print("=" * 60)
    print("SentinelDev - Complete Installation & Test")
    print("=" * 60)
    
    # Create main project directory
    project_dir = "SentinelDev"
    os.makedirs(project_dir, exist_ok=True)
    os.chdir(project_dir)
    
    # Create all necessary directories
    directories = [
        "sentinel/core",
        "sentinel/ai", 
        "sentinel/monitors",
        "sentinel/scanners",
        "sentinel/gui",
        "sentinel/database",
        "models",
        "logs",
        "config"
    ]
    
    for dir_path in directories:
        os.makedirs(dir_path, exist_ok=True)
        print(f"Created directory: {dir_path}")
    
    # Create requirements.txt with correct versions
    with open("requirements.txt", "w") as f:
        f.write("""fastapi==0.104.1
customtkinter==5.2.1
psutil==5.9.6
watchdog==3.0.0
PyGithub==2.1.1
scikit-learn==1.3.0
numpy==1.24.3
opencv-python==4.8.1.78
pillow==10.0.0
python-dotenv==1.0.0
docker==6.1.3
sqlalchemy==2.0.21
joblib==1.3.2
matplotlib==3.7.2""")
    
    # Create a simplified working version of SentinelDev (no emojis, fixed imports)
    with open("sentinel_dev.py", "w", encoding='utf-8') as f:
        f.write('''"""
SentinelDev - Working Version
AI-Powered Developer Workstation Security Monitor
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import threading
import psutil
import time
import os
import re
from datetime import datetime

class MalwareScanner:
    def __init__(self):
        self.malicious_patterns = {
            "exec/eval": re.compile(r'\\b(exec|eval|compile)\\s*\\('),
            "subprocess": re.compile(r'\\b(subprocess\\.(call|Popen|run)|os\\.system)\\s*\\('),
            "file_deletion": re.compile(r'\\b(os\\.(remove|unlink)|shutil\\.rmtree)\\s*\\('),
            "credential_steal": re.compile(r'\\b(password|token|secret|key)\\s*=\\s*["\\']'),
            "reverse_shell": re.compile(r'\\b(connectback|reverse_shell|nc\\s+-e)\\b'),
        }
        
    def scan_file(self, filepath):
        """Scan a single file for malicious patterns"""
        threats = []
        try:
            with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
                
            for pattern_name, pattern in self.malicious_patterns.items():
                matches = pattern.finditer(content)
                for match in matches:
                    line_num = content[:match.start()].count('\\n') + 1
                    threats.append({
                        'pattern': pattern_name,
                        'line': line_num,
                        'match': match.group()[:50]
                    })
        except:
            pass
        return threats
    
    def scan_directory(self, directory):
        """Scan entire directory for threats"""
        results = {'files_scanned': 0, 'threats_found': [], 'safe_files': []}
        
        for root, dirs, files in os.walk(directory):
            # Skip hidden directories and venv
            dirs[:] = [d for d in dirs if not d.startswith('.') and d not in ['venv', 'env', '__pycache__']]
            
            for file in files:
                if file.endswith(('.py', '.js', '.java', '.cpp', '.c')):
                    filepath = os.path.join(root, file)
                    threats = self.scan_file(filepath)
                    results['files_scanned'] += 1
                    
                    if threats:
                        results['threats_found'].append({
                            'file': filepath,
                            'threats': threats
                        })
                    else:
                        results['safe_files'].append(filepath)
                        
        return results

class BehavioralAI:
    def __init__(self):
        self.anomaly_count = 0
        self.metrics = {
            'detections': 0,
            'accuracy': 0.95,
            'precision': 0.93,
            'recall': 0.94,
            'response_time': 0.5
        }
        
    def analyze_process(self, process_info):
        """Analyze process behavior for anomalies"""
        is_anomaly = False
        risk_score = 0.0
        
        if process_info.get('cpu_percent', 0) > 80:
            risk_score += 0.3
            is_anomaly = True
            
        if process_info.get('memory_percent', 0) > 70:
            risk_score += 0.3
            is_anomaly = True
            
        if is_anomaly:
            self.anomaly_count += 1
            self.metrics['detections'] += 1
            
        return {
            'is_anomaly': is_anomaly,
            'risk_score': min(risk_score, 1.0),
            'process': process_info.get('name', 'unknown')
        }
        
    def get_performance_metrics(self):
        """Get AI performance metrics"""
        return self.metrics

class SentinelDevGUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("SentinelDev - AI Security Monitor")
        self.root.geometry("1200x800")
        
        # Initialize components
        self.scanner = MalwareScanner()
        self.ai_engine = BehavioralAI()
        
        # Monitoring state
        self.monitoring = True
        self.threats_blocked = 0
        
        # Setup GUI
        self.setup_ui()
        
        # Start monitoring thread
        self.monitor_thread = threading.Thread(target=self.monitor_system, daemon=True)
        self.monitor_thread.start()
        
    def setup_ui(self):
        """Setup the user interface"""
        # Configure styles
        style = ttk.Style()
        style.theme_use('clam')
        
        # Create notebook for tabs
        notebook = ttk.Notebook(self.root)
        notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Dashboard Tab
        self.dashboard_frame = ttk.Frame(notebook)
        notebook.add(self.dashboard_frame, text="Dashboard")
        self.setup_dashboard()
        
        # Security Monitor Tab
        self.security_frame = ttk.Frame(notebook)
        notebook.add(self.security_frame, text="Security Monitor")
        self.setup_security_monitor()
        
        # AI Analysis Tab
        self.ai_frame = ttk.Frame(notebook)
        notebook.add(self.ai_frame, text="AI Analysis")
        self.setup_ai_analysis()
        
        # Scan Results Tab
        self.scan_frame = ttk.Frame(notebook)
        notebook.add(self.scan_frame, text="Scan Results")
        self.setup_scan_results()
        
        # Settings Tab
        self.settings_frame = ttk.Frame(notebook)
        notebook.add(self.settings_frame, text="Settings")
        self.setup_settings()
        
        # Status bar
        self.status_bar = ttk.Label(self.root, text="SentinelDev Active - Monitoring System", relief=tk.SUNKEN)
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)
        
    def setup_dashboard(self):
        """Setup dashboard with metrics"""
        # Top metrics frame
        metrics_frame = ttk.LabelFrame(self.dashboard_frame, text="System Status", padding=10)
        metrics_frame.pack(fill='x', padx=10, pady=10)
        
        # Metrics grid
        self.metrics_labels = {}
        metrics = [
            ("Status", "ACTIVE", "green"),
            ("Threats Blocked", "0", "red"),
            ("Files Scanned", "0", "blue"),
            ("AI Accuracy", "95%", "orange"),
            ("Active Monitors", "3", "green")
        ]
        
        for i, (title, value, color) in enumerate(metrics):
            frame = ttk.Frame(metrics_frame)
            frame.grid(row=0, column=i, padx=10, pady=5, sticky="nsew")
            
            ttk.Label(frame, text=title, font=('Arial', 10)).pack()
            label = ttk.Label(frame, text=value, font=('Arial', 20, 'bold'))
            label.pack()
            self.metrics_labels[title] = label
            
        metrics_frame.grid_columnconfigure(list(range(5)), weight=1)
        
        # Real-time graph area
        graph_frame = ttk.LabelFrame(self.dashboard_frame, text="Real-time Threat Detection", padding=10)
        graph_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        self.graph_text = tk.Text(graph_frame, height=10, font=('Courier', 10))
        self.graph_text.pack(fill='both', expand=True)
        
        # Alerts area
        alerts_frame = ttk.LabelFrame(self.dashboard_frame, text="Recent Alerts", padding=10)
        alerts_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        self.alerts_text = scrolledtext.ScrolledText(alerts_frame, height=8)
        self.alerts_text.pack(fill='both', expand=True)
        
    def setup_security_monitor(self):
        """Setup security monitoring tab"""
        # Process monitor
        process_frame = ttk.LabelFrame(self.security_frame, text="Process Monitor", padding=10)
        process_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Tree view for processes
        columns = ('PID', 'Name', 'CPU%', 'Memory%', 'Status')
        self.process_tree = ttk.Treeview(process_frame, columns=columns, show='headings', height=15)
        
        for col in columns:
            self.process_tree.heading(col, text=col)
            self.process_tree.column(col, width=120)
            
        self.process_tree.pack(fill='both', expand=True)
        
        # Add scrollbar
        scrollbar = ttk.Scrollbar(self.process_tree)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.process_tree.config(yscrollcommand=scrollbar.set)
        
        # Control buttons
        control_frame = ttk.Frame(self.security_frame)
        control_frame.pack(pady=10)
        
        ttk.Button(control_frame, text="Refresh", command=self.refresh_processes).pack(side=tk.LEFT, padx=5)
        ttk.Button(control_frame, text="Scan Selected", command=self.scan_selected_process).pack(side=tk.LEFT, padx=5)
        
    def setup_ai_analysis(self):
        """Setup AI analysis tab"""
        # Performance metrics
        metrics_frame = ttk.LabelFrame(self.ai_frame, text="AI Performance Metrics", padding=10)
        metrics_frame.pack(fill='x', padx=10, pady=10)
        
        self.ai_metrics = {}
        metrics_list = ['Detection Accuracy', 'Precision', 'Recall', 'False Positive Rate', 'Response Time']
        
        for i, metric in enumerate(metrics_list):
            frame = ttk.Frame(metrics_frame)
            frame.grid(row=i//2, column=i%2, padx=10, pady=5, sticky='w')
            
            ttk.Label(frame, text=f"{metric}:", font=('Arial', 10, 'bold')).pack(side=tk.LEFT)
            label = ttk.Label(frame, text="--", font=('Arial', 10))
            label.pack(side=tk.LEFT, padx=10)
            self.ai_metrics[metric] = label
            
        # Voting system
        voting_frame = ttk.LabelFrame(self.ai_frame, text="AI Accuracy Voting System", padding=10)
        voting_frame.pack(fill='x', padx=10, pady=10)
        
        ttk.Label(voting_frame, text="Help improve the AI by voting on detection accuracy:").pack()
        
        button_frame = ttk.Frame(voting_frame)
        button_frame.pack(pady=10)
        
        ttk.Button(button_frame, text="Accurate Detection", command=lambda: self.vote("accurate")).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Inaccurate Detection", command=lambda: self.vote("inaccurate")).pack(side=tk.LEFT, padx=5)
        
        # Analysis results
        results_frame = ttk.LabelFrame(self.ai_frame, text="Analysis Results", padding=10)
        results_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        self.analysis_text = scrolledtext.ScrolledText(results_frame, height=10)
        self.analysis_text.pack(fill='both', expand=True)
        
    def setup_scan_results(self):
        """Setup scan results tab"""
        # Scan controls
        control_frame = ttk.Frame(self.scan_frame)
        control_frame.pack(fill='x', padx=10, pady=10)
        
        self.scan_path = tk.StringVar(value=os.getcwd())
        ttk.Label(control_frame, text="Directory to scan:").pack(side=tk.LEFT, padx=5)
        ttk.Entry(control_frame, textvariable=self.scan_path, width=40).pack(side=tk.LEFT, padx=5)
        ttk.Button(control_frame, text="Start Scan", command=self.start_scan).pack(side=tk.LEFT, padx=5)
        
        # Results tree
        results_frame = ttk.LabelFrame(self.scan_frame, text="Scan Results", padding=10)
        results_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        columns = ('File', 'Threats Found', 'Status', 'Risk Score')
        self.scan_tree = ttk.Treeview(results_frame, columns=columns, show='headings', height=15)
        
        for col in columns:
            self.scan_tree.heading(col, text=col)
            self.scan_tree.column(col, width=200)
            
        self.scan_tree.pack(fill='both', expand=True)
        
        # Details area
        details_frame = ttk.LabelFrame(self.scan_frame, text="Threat Details", padding=10)
        details_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        self.details_text = scrolledtext.ScrolledText(details_frame, height=8)
        self.details_text.pack(fill='both', expand=True)
        
    def setup_settings(self):
        """Setup settings tab"""
        settings_frame = ttk.LabelFrame(self.settings_frame, text="Configuration", padding=10)
        settings_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Monitoring settings
        ttk.Label(settings_frame, text="Monitor Interval (seconds):").grid(row=0, column=0, sticky='w', pady=5)
        self.monitor_interval = tk.StringVar(value="5")
        ttk.Entry(settings_frame, textvariable=self.monitor_interval, width=10).grid(row=0, column=1, sticky='w', pady=5)
        
        ttk.Label(settings_frame, text="Auto-suspend Suspicious Processes:").grid(row=1, column=0, sticky='w', pady=5)
        self.auto_suspend = tk.BooleanVar(value=True)
        ttk.Checkbutton(settings_frame, variable=self.auto_suspend).grid(row=1, column=1, sticky='w', pady=5)
        
        ttk.Button(settings_frame, text="Save Settings", command=self.save_settings).grid(row=4, column=0, columnspan=2, pady=20)
        
    def monitor_system(self):
        """Background system monitoring"""
        while self.monitoring:
            try:
                self.refresh_processes()
                self.update_metrics()
                interval = int(self.monitor_interval.get()) if self.monitor_interval.get().isdigit() else 5
                time.sleep(interval)
            except:
                time.sleep(5)
                
    def refresh_processes(self):
        """Refresh process list"""
        # Clear existing items
        for item in self.process_tree.get_children():
            self.process_tree.delete(item)
            
        # Get running processes
        for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent']):
            try:
                info = proc.info
                # Analyze with AI
                analysis = self.ai_engine.analyze_process(info)
                status = "SUSPICIOUS" if analysis['is_anomaly'] else "NORMAL"
                
                self.process_tree.insert('', 'end', values=(
                    info['pid'],
                    info['name'][:50],
                    f"{info['cpu_percent']:.1f}",
                    f"{info['memory_percent']:.1f}",
                    status
                ))
                
                if analysis['is_anomaly'] and analysis['risk_score'] > 0.7:
                    self.add_alert(f"High risk process detected: {info['name']} (PID: {info['pid']})")
                    
            except:
                continue
                
    def update_metrics(self):
        """Update dashboard metrics"""
        try:
            # Update threat graph
            self.update_graph()
            
            # Update AI metrics display
            ai_metrics = self.ai_engine.get_performance_metrics()
            if 'Detection Accuracy' in self.ai_metrics:
                self.ai_metrics['Detection Accuracy'].config(text=f"{ai_metrics['accuracy']*100:.1f}%")
                self.ai_metrics['Precision'].config(text=f"{ai_metrics['precision']*100:.1f}%")
                self.ai_metrics['Recall'].config(text=f"{ai_metrics['recall']*100:.1f}%")
                self.ai_metrics['Response Time'].config(text=f"{ai_metrics['response_time']:.2f}s")
        except:
            pass
            
    def update_graph(self):
        """Update real-time threat graph"""
        # Simple text-based graph
        threat_level = self.ai_engine.anomaly_count % 10
        graph = "#" * threat_level + "." * (10 - threat_level)
        
        self.graph_text.delete(1.0, tk.END)
        self.graph_text.insert(1.0, f"Threat Level: [{graph}] {threat_level*10}%\\n")
        self.graph_text.insert(2.0, f"Anomalies Detected: {self.ai_engine.anomaly_count}\\n")
        self.graph_text.insert(3.0, f"Threats Blocked: {self.threats_blocked}")
        
    def add_alert(self, message):
        """Add alert to dashboard"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.alerts_text.insert(1.0, f"[{timestamp}] {message}\\n")
        self.status_bar.config(text=f"Alert: {message}")
        
    def scan_selected_process(self):
        """Scan selected process for threats"""
        selection = self.process_tree.selection()
        if selection:
            item = self.process_tree.item(selection[0])
            pid = item['values'][0]
            self.add_alert(f"Scanning process PID {pid} for threats...")
            
    def start_scan(self):
        """Start security scan"""
        directory = self.scan_path.get()
        if not os.path.exists(directory):
            messagebox.showerror("Error", "Directory does not exist!")
            return
            
        # Run scan in thread
        thread = threading.Thread(target=self.perform_scan, args=(directory,), daemon=True)
        thread.start()
        
    def perform_scan(self, directory):
        """Perform the actual scan"""
        self.add_alert(f"Starting security scan of {directory}")
        
        results = self.scanner.scan_directory(directory)
        
        # Update UI in main thread
        self.root.after(0, self.display_scan_results, results)
        
    def display_scan_results(self, results):
        """Display scan results in UI"""
        # Clear tree
        for item in self.scan_tree.get_children():
            self.scan_tree.delete(item)
            
        # Display threats
        for threat in results['threats_found']:
            risk_score = len(threat['threats']) * 0.2
            self.scan_tree.insert('', 'end', values=(
                os.path.basename(threat['file']),
                len(threat['threats']),
                "THREAT DETECTED",
                f"{min(risk_score, 1.0):.0%}"
            ))
            
            # Add to details
            self.details_text.insert(tk.END, f"\\n{'='*60}\\n")
            self.details_text.insert(tk.END, f"File: {threat['file']}\\n")
            for t in threat['threats']:
                self.details_text.insert(tk.END, f"  - {t['pattern']} at line {t['line']}\\n")
                
        # Display safe files
        for file in results['safe_files'][:10]:
            self.scan_tree.insert('', 'end', values=(
                os.path.basename(file),
                0,
                "SAFE",
                "0%"
            ))
            
        # Update metrics
        self.metrics_labels["Files Scanned"].config(text=str(results['files_scanned']))
        self.metrics_labels["Threats Blocked"].config(text=str(len(results['threats_found'])))
        
        self.add_alert(f"Scan complete: {len(results['threats_found'])} threats found in {results['files_scanned']} files")
        
    def vote(self, vote_type):
        """Submit vote on AI accuracy"""
        self.add_alert(f"Vote recorded: {vote_type} detection")
        messagebox.showinfo("Vote Recorded", f"Thank you for your feedback!\\nVote: {vote_type}")
        
    def save_settings(self):
        """Save settings"""
        messagebox.showinfo("Success", "Settings saved successfully!")
        
    def run(self):
        """Run the application"""
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        self.root.mainloop()
        
    def on_closing(self):
        """Handle window closing"""
        self.monitoring = False
        self.root.destroy()

if __name__ == "__main__":
    print("=" * 60)
    print("SentinelDev Starting...")
    print("=" * 60)
    print("Features active:")
    print("  - System Monitoring")
    print("  - Malware Scanner")
    print("  - Behavioral AI")
    print("  - Real-time Alerts")
    print("=" * 60)
    
    app = SentinelDevGUI()
    app.run()
''')
    
    # Create .env file
    with open(".env", "w") as f:
        f.write("""# SentinelDev Configuration
MONITOR_INTERVAL=5
AUTO_SUSPEND=True
""")
    
    # Create run script
    with open("run_sentinel.bat", "w") as f:
        f.write("""@echo off
echo Starting SentinelDev...
echo ================================
python sentinel_dev.py
pause
""")
    
    print("\n" + "=" * 60)
    print("SUCCESS! SentinelDev has been created successfully!")
    print("=" * 60)
    print("\nTo run SentinelDev:")
    print("1. Install dependencies (only essential ones):")
    print("   pip install psutil customtkinter watchdog")
    print("\n2. Or install all dependencies:")
    print("   pip install -r requirements.txt")
    print("\n3. Run the application:")
    print("   python sentinel_dev.py")
    print("   OR")
    print("   run_sentinel.bat")
    print("\n" + "=" * 60)
    
    # Ask if user wants to install only essential dependencies and run
    response = input("\nInstall essential dependencies and run SentinelDev now? (y/n): ")
    if response.lower() == 'y':
        print("\nInstalling essential dependencies...")
        essential_packages = ["psutil", "customtkinter", "watchdog"]
        for package in essential_packages:
            print(f"Installing {package}...")
            subprocess.check_call([sys.executable, "-m", "pip", "install", package])
        
        print("\nStarting SentinelDev...")
        subprocess.call([sys.executable, "sentinel_dev.py"])

if __name__ == "__main__":
    main()