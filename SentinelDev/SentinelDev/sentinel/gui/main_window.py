"""
SentinelDev GUI - CustomTkinter Professional Interface
"""

import customtkinter as ctk
from tkinter import ttk, messagebox
import threading
import logging
from datetime import datetime
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure

class SentinelGUI:
    """Professional GUI for SentinelDev"""
    
    def __init__(self, app):
        self.app = app
        self.logger = logging.getLogger(__name__)
        
        # Configure CustomTkinter
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        
        # Create main window
        self.root = ctk.CTk()
        self.root.title("SentinelDev - AI Security Monitor")
        self.root.geometry("1400x800")
        
        # Setup GUI
        self._setup_ui()
        
        # Start update thread
        self.running = True
        self.update_thread = threading.Thread(target=self._update_loop, daemon=True)
        self.update_thread.start()
        
    def _setup_ui(self):
        """Setup user interface"""
        # Create main container
        self.main_container = ctk.CTkFrame(self.root)
        self.main_container.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Create sidebar
        self.sidebar = ctk.CTkFrame(self.main_container, width=250, corner_radius=10)
        self.sidebar.pack(side="left", fill="y", padx=(0, 10))
        self.sidebar.pack_propagate(False)
        
        # Sidebar title
        title_label = ctk.CTkLabel(
            self.sidebar,
            text="SentinelDev",
            font=ctk.CTkFont(size=24, weight="bold")
        )
        title_label.pack(pady=20)
        
        # Navigation buttons
        nav_buttons = [
            ("Dashboard", self._show_dashboard),
            ("Security Monitor", self._show_monitor),
            ("AI Analysis", self._show_ai_analysis),
            ("Scan Results", self._show_scans),
            ("Settings", self._show_settings),
            ("Performance Metrics", self._show_metrics)
        ]
        
        for text, command in nav_buttons:
            btn = ctk.CTkButton(
                self.sidebar,
                text=text,
                command=command,
                height=40,
                font=ctk.CTkFont(size=14)
            )
            btn.pack(pady=5, padx=10, fill="x")
        
        # Status indicator
        self.status_frame = ctk.CTkFrame(self.sidebar)
        self.status_frame.pack(side="bottom", pady=20, padx=10, fill="x")
        
        self.status_indicator = ctk.CTkLabel(
            self.status_frame,
            text="● Active",
            font=ctk.CTkFont(size=12),
            text_color="green"
        )
        self.status_indicator.pack()
        
        # Main content area
        self.content_frame = ctk.CTkFrame(self.main_container)
        self.content_frame.pack(side="right", fill="both", expand=True)
        
        # Show dashboard by default
        self._show_dashboard()
        
    def _show_dashboard(self):
        """Show dashboard view"""
        self._clear_content()
        
        # Title
        title = ctk.CTkLabel(
            self.content_frame,
            text="Security Dashboard",
            font=ctk.CTkFont(size=28, weight="bold")
        )
        title.pack(pady=20)
        
        # Metrics grid
        metrics_frame = ctk.CTkFrame(self.content_frame)
        metrics_frame.pack(pady=20, padx=20, fill="x")
        
        # Create metric cards
        metrics = [
            ("Threats Blocked", "0", "red"),
            ("Files Scanned", "0", "blue"),
            ("Active Monitors", "3", "green"),
            ("AI Accuracy", "0%", "orange")
        ]
        
        self.metric_labels = {}
        
        for i, (title, value, color) in enumerate(metrics):
            card = ctk.CTkFrame(metrics_frame)
            card.grid(row=0, column=i, padx=10, pady=10, sticky="nsew")
            
            title_label = ctk.CTkLabel(card, text=title, font=ctk.CTkFont(size=14))
            title_label.pack(pady=(10, 5))
            
            value_label = ctk.CTkLabel(
                card,
                text=value,
                font=ctk.CTkFont(size=32, weight="bold"),
                text_color=color
            )
            value_label.pack(pady=(5, 10))
            
            self.metric_labels[title] = value_label
            
        metrics_frame.grid_columnconfigure(list(range(4)), weight=1)
        
        # Real-time graph
        graph_frame = ctk.CTkFrame(self.content_frame)
        graph_frame.pack(pady=20, padx=20, fill="both", expand=True)
        
        # Create matplotlib figure
        self.fig = Figure(figsize=(8, 4), dpi=100, facecolor='#2b2b2b')
        self.ax = self.fig.add_subplot(111)
        self.ax.set_facecolor('#2b2b2b')
        self.ax.set_title("Real-time Threat Detection", color='white')
        self.ax.set_xlabel("Time", color='white')
        self.ax.set_ylabel("Threat Level", color='white')
        self.ax.tick_params(colors='white')
        
        self.canvas = FigureCanvasTkAgg(self.fig, master=graph_frame)
        self.canvas.get_tk_widget().pack(fill="both", expand=True)
        
        # Recent alerts
        alerts_frame = ctk.CTkFrame(self.content_frame)
        alerts_frame.pack(pady=20, padx=20, fill="both", expand=True)
        
        alerts_label = ctk.CTkLabel(
            alerts_frame,
            text="Recent Alerts",
            font=ctk.CTkFont(size=18, weight="bold")
        )
        alerts_label.pack(pady=10)
        
        self.alerts_text = ctk.CTkTextbox(alerts_frame, height=150)
        self.alerts_text.pack(pady=10, padx=10, fill="both", expand=True)
        
    def _show_monitor(self):
        """Show security monitor view"""
        self._clear_content()
        
        title = ctk.CTkLabel(
            self.content_frame,
            text="Security Monitor",
            font=ctk.CTkFont(size=28, weight="bold")
        )
        title.pack(pady=20)
        
        # Create notebook for tabs
        notebook = ttk.Notebook(self.content_frame)
        notebook.pack(pady=20, padx=20, fill="both", expand=True)
        
        # IDE Monitor tab
        ide_frame = ctk.CTkFrame(notebook)
        notebook.add(ide_frame, text="IDE Monitor")
        
        ide_status = ctk.CTkLabel(
            ide_frame,
            text="Monitoring VS Code and extensions...",
            font=ctk.CTkFont(size=14)
        )
        ide_status.pack(pady=20)
        
        self.ide_process_list = ctk.CTkTextbox(ide_frame, height=300)
        self.ide_process_list.pack(pady=10, padx=10, fill="both", expand=True)
        
        # Process Monitor tab
        process_frame = ctk.CTkFrame(notebook)
        notebook.add(process_frame, text="Process Monitor")
        
        self.process_tree = ttk.Treeview(
            process_frame,
            columns=("PID", "Name", "CPU", "Memory", "Status"),
            show="headings"
        )
        
        for col in ("PID", "Name", "CPU", "Memory", "Status"):
            self.process_tree.heading(col, text=col)
            self.process_tree.column(col, width=100)
            
        self.process_tree.pack(pady=10, padx=10, fill="both", expand=True)
        
        # GitHub Monitor tab
        github_frame = ctk.CTkFrame(notebook)
        notebook.add(github_frame, text="GitHub Monitor")
        
        self.github_events = ctk.CTkTextbox(github_frame, height=300)
        self.github_events.pack(pady=10, padx=10, fill="both", expand=True)
        
    def _show_ai_analysis(self):
        """Show AI analysis view"""
        self._clear_content()
        
        title = ctk.CTkLabel(
            self.content_frame,
            text="AI Behavioral Analysis",
            font=ctk.CTkFont(size=28, weight="bold")
        )
        title.pack(pady=20)
        
        # Voting system frame
        voting_frame = ctk.CTkFrame(self.content_frame)
        voting_frame.pack(pady=20, padx=20, fill="x")
        
        voting_label = ctk.CTkLabel(
            voting_frame,
            text="AI Performance Voting System",
            font=ctk.CTkFont(size=20, weight="bold")
        )
        voting_label.pack(pady=10)
        
        # Voting buttons
        button_frame = ctk.CTkFrame(voting_frame)
        button_frame.pack(pady=10)
        
        accurate_btn = ctk.CTkButton(
            button_frame,
            text="✓ Accurate Detection",
            command=lambda: self._vote("accurate"),
            fg_color="green"
        )
        accurate_btn.pack(side="left", padx=10)
        
        inaccurate_btn = ctk.CTkButton(
            button_frame,
            text="✗ Inaccurate Detection",
            command=lambda: self._vote("inaccurate"),
            fg_color="red"
        )
        inaccurate_btn.pack(side="left", padx=10)
        
        # Model training section
        train_frame = ctk.CTkFrame(self.content_frame)
        train_frame.pack(pady=20, padx=20, fill="x")
        
        train_label = ctk.CTkLabel(
            train_frame,
            text="Train AI with Custom Dataset",
            font=ctk.CTkFont(size=20, weight="bold")
        )
        train_label.pack(pady=10)
        
        self.model_path_entry = ctk.CTkEntry(
            train_frame,
            placeholder_text="Path to training dataset",
            width=400
        )
        self.model_path_entry.pack(pady=10)
        
        train_btn = ctk.CTkButton(
            train_frame,
            text="Train AI Model",
            command=self._train_model
        )
        train_btn.pack(pady=10)
        
        # Analysis results
        results_frame = ctk.CTkFrame(self.content_frame)
        results_frame.pack(pady=20, padx=20, fill="both", expand=True)
        
        results_label = ctk.CTkLabel(
            results_frame,
            text="Analysis Results",
            font=ctk.CTkFont(size=18, weight="bold")
        )
        results_label.pack(pady=10)
        
        self.analysis_results = ctk.CTkTextbox(results_frame, height=300)
        self.analysis_results.pack(pady=10, padx=10, fill="both", expand=True)
        
    def _show_scans(self):
        """Show scan results view"""
        self._clear_content()
        
        title = ctk.CTkLabel(
            self.content_frame,
            text="Scan Results",
            font=ctk.CTkFont(size=28, weight="bold")
        )
        title.pack(pady=20)
        
        # Scan results tree
        self.scan_tree = ttk.Treeview(
            self.content_frame,
            columns=("Time", "Repository", "Threats", "Status"),
            show="headings"
        )
        
        for col in ("Time", "Repository", "Threats", "Status"):
            self.scan_tree.heading(col, text=col)
            self.scan_tree.column(col, width=150)
            
        self.scan_tree.pack(pady=10, padx=20, fill="both", expand=True)
        
    def _show_settings(self):
        """Show settings view"""
        self._clear_content()
        
        title = ctk.CTkLabel(
            self.content_frame,
            text="Settings",
            font=ctk.CTkFont(size=28, weight="bold")
        )
        title.pack(pady=20)
        
        settings_frame = ctk.CTkFrame(self.content_frame)
        settings_frame.pack(pady=20, padx=20, fill="both", expand=True)
        
        # Configuration options
        configs = [
            ("Monitor Interval (seconds):", "monitor_interval", 5),
            ("Scan Interval (seconds):", "scan_interval", 60),
            ("AI Confidence Threshold:", "ai_threshold", 0.85),
            ("Auto-suspend Processes:", "auto_suspend", True),
            ("Auto-revoke Tokens:", "auto_revoke", True)
        ]
        
        self.settings_vars = {}
        
        for i, (label, key, default) in enumerate(configs):
            row_frame = ctk.CTkFrame(settings_frame)
            row_frame.pack(pady=10, fill="x", padx=20)
            
            ctk.CTkLabel(row_frame, text=label, width=200).pack(side="left", padx=10)
            
            if isinstance(default, bool):
                var = ctk.BooleanVar(value=default)
                checkbox = ctk.CTkCheckBox(row_frame, text="", variable=var)
                checkbox.pack(side="left")
                self.settings_vars[key] = var
            else:
                var = ctk.StringVar(value=str(default))
                entry = ctk.CTkEntry(row_frame, textvariable=var, width=150)
                entry.pack(side="left")
                self.settings_vars[key] = var
                
        save_btn = ctk.CTkButton(
            settings_frame,
            text="Save Settings",
            command=self._save_settings,
            fg_color="green"
        )
        save_btn.pack(pady=20)
        
    def _show_metrics(self):
        """Show performance metrics"""
        self._clear_content()
        
        title = ctk.CTkLabel(
            self.content_frame,
            text="AI Performance Metrics",
            font=ctk.CTkFont(size=28, weight="bold")
        )
        title.pack(pady=20)
        
        # Get metrics from AI engine
        metrics = self.app.get_ai_performance_metrics()
        
        metrics_frame = ctk.CTkFrame(self.content_frame)
        metrics_frame.pack(pady=20, padx=20, fill="both", expand=True)
        
        # Display metrics in grid
        row = 0
        for key, value in metrics.items():
            label = ctk.CTkLabel(
                metrics_frame,
                text=f"{key.replace('_', ' ').title()}:",
                font=ctk.CTkFont(size=14, weight="bold")
            )
            label.grid(row=row, column=0, pady=5, padx=10, sticky="w")
            
            value_label = ctk.CTkLabel(
                metrics_frame,
                text=f"{value:.2%}" if isinstance(value, float) else str(value),
                font=ctk.CTkFont(size=14)
            )
            value_label.grid(row=row, column=1, pady=5, padx=10, sticky="w")
            
            row += 1
            
    def _clear_content(self):
        """Clear content frame"""
        for widget in self.content_frame.winfo_children():
            widget.destroy()
            
    def _update_loop(self):
        """Background update loop"""
        import psutil
        import time
        
        threat_data = []
        
        while self.running:
            try:
                # Update metrics
                metrics = self.app.get_ai_performance_metrics()
                
                # Update dashboard metrics if visible
                if hasattr(self, 'metric_labels'):
                    # Update values
                    self.metric_labels["Threats Blocked"].configure(
                        text=str(metrics.get("threats_detected", 0))
                    )
                    self.metric_labels["AI Accuracy"].configure(
                        text=f"{metrics.get('detection_accuracy', 0):.1%}"
                    )
                    
                # Update process list
                if hasattr(self, 'process_tree'):
                    # Clear existing items
                    for item in self.process_tree.get_children():
                        self.process_tree.delete(item)
                        
                    # Add running processes
                    for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent']):
                        try:
                            self.process_tree.insert("", "end", values=(
                                proc.info['pid'],
                                proc.info['name'][:50],
                                f"{proc.info['cpu_percent']:.1f}%",
                                f"{proc.info['memory_percent']:.1f}%",
                                "Running"
                            ))
                        except:
                            continue
                            
                # Update graph
                if hasattr(self, 'ax'):
                    threat_data.append(metrics.get("threat_detection_rate", 0))
                    if len(threat_data) > 50:
                        threat_data.pop(0)
                        
                    self.ax.clear()
                    self.ax.plot(threat_data, color='red', linewidth=2)
                    self.ax.set_title("Real-time Threat Detection", color='white')
                    self.ax.set_xlabel("Time", color='white')
                    self.ax.set_ylabel("Threat Level", color='white')
                    self.ax.tick_params(colors='white')
                    self.ax.set_facecolor('#2b2b2b')
                    self.fig.tight_layout()
                    self.canvas.draw()
                    
                time.sleep(2)
                
            except Exception as e:
                self.logger.error(f"Update error: {e}")
                time.sleep(5)
                
    def _vote(self, vote_type: str):
        """Submit AI performance vote"""
        try:
            # Log vote to database
            self.app.database.log_ai_vote(vote_type, datetime.now())
            
            messagebox.showinfo(
                "Vote Recorded",
                f"Thank you for your feedback! Your vote '{vote_type}' has been recorded."
            )
            
            # Add to analysis results
            if hasattr(self, 'analysis_results'):
                self.analysis_results.insert(
                    "end",
                    f"[{datetime.now().strftime('%H:%M:%S')}] Vote: {vote_type}\n"
                )
                
        except Exception as e:
            messagebox.showerror("Error", f"Failed to record vote: {e}")
            
    def _train_model(self):
        """Train AI model with custom dataset"""
        model_path = self.model_path_entry.get()
        
        if not model_path:
            messagebox.showwarning("Warning", "Please enter a valid dataset path")
            return
            
        try:
            # Train the AI engine
            success = self.app.behavioral_engine.train_on_data(model_path)
            
            if success:
                messagebox.showinfo(
                    "Training Complete",
                    "AI model has been successfully trained with the provided dataset!"
                )
                
                # Update analysis results
                if hasattr(self, 'analysis_results'):
                    self.analysis_results.insert(
                        "end",
                        f"[{datetime.now().strftime('%H:%M:%S')}] Model training completed: {model_path}\n"
                    )
            else:
                messagebox.showerror("Error", "Training failed. Check the dataset format.")
                
        except Exception as e:
            messagebox.showerror("Error", f"Training error: {e}")
            
    def _save_settings(self):
        """Save settings"""
        try:
            # Update config with new settings
            self.app.config.monitor_interval = int(self.settings_vars["monitor_interval"].get())
            self.app.config.scan_interval = int(self.settings_vars["scan_interval"].get())
            self.app.config.ai_confidence_threshold = float(self.settings_vars["ai_threshold"].get())
            self.app.config.auto_suspend_processes = self.settings_vars["auto_suspend"].get()
            self.app.config.auto_revoke_tokens = self.settings_vars["auto_revoke"].get()
            
            messagebox.showinfo("Success", "Settings saved successfully!")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save settings: {e}")
            
    def run(self):
        """Run the GUI"""
        self.root.mainloop()
        self.running = False
