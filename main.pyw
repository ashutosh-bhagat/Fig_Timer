import sys
import threading
import time

from PyQt5.QtWidgets import QApplication, QMessageBox
from PyQt5.QtCore import QTimer, pyqtSignal, QObject
from ui import TimeTrackerUI
from timer import TimerManager
from biometric import verify_fingerprint
from storage import StorageManager

class TimerSignals(QObject):
    status_updated = pyqtSignal(str)
    timer_updated = pyqtSignal(str, int, str)
    controls_enabled = pyqtSignal(bool)

class TimeTrackerApp:
    def __init__(self):
        self.app = QApplication(sys.argv)
        self.ui = TimeTrackerUI()
        self.ui.show()

        # Initialize storage
        self.storage = StorageManager()
        
        self.timer_running = False
        self.timer = TimerManager(self.handle_timer_update, self.storage)
        self.signals = TimerSignals()
        
        # Connect signals
        self.signals.status_updated.connect(self.ui.update_status)
        self.signals.timer_updated.connect(self.ui.update_circular_timer)
        self.signals.controls_enabled.connect(self.ui.enable_controls)
        
        # Update statistics periodically
        self.stats_timer = QTimer()
        self.stats_timer.timeout.connect(self.update_statistics)
        self.stats_timer.start(1000)  # Update every second
        
        # Connect UI buttons
        self.ui.start_button.clicked.connect(self.start_timer)
        self.ui.stop_button.clicked.connect(self.stop_timer)
        self.ui.reset_button.clicked.connect(self.reset_timer)
        
        # Add focus mode toggle button
        self.ui.focus_mode_button.clicked.connect(self.toggle_focus_mode)
        
        # Start fingerprint listener in background
        self.listener_thread = threading.Thread(target=self.fingerprint_listener, daemon=True)
        self.listener_thread.start()
        
        # Timer for UI updates
        self.ui_timer = QTimer()
        self.ui_timer.timeout.connect(self.update_ui)
        self.ui_timer.start(100)  # Update every 100ms for smooth animation

    def handle_timer_update(self, time_str, target_time=0, mode="normal"):
        """Handle timer updates from the timer manager"""
        if mode in ["focus", "break"]:
            # Focus mode update
            self.signals.timer_updated.emit(time_str, target_time, mode)
            if mode == "focus":
                self.signals.status_updated.emit(f"Focus Session {self.timer.session_count + 1}")
            else:
                self.signals.status_updated.emit("Break Time - Take a rest!")
        else:
            # Normal timer update
            self.signals.timer_updated.emit(time_str, 0, "normal")

    def start_timer(self):
        """Start the timer (can be normal or focus mode)"""
        print(f"DEBUG: start_timer called, timer_running: {self.timer_running}")
        if not self.timer_running:
            focus_mode = self.ui.focus_mode_button.isChecked()
            print(f"DEBUG: Starting timer with focus_mode: {focus_mode}")
            self.timer.start(focus_mode)
            self.timer_running = True
            
            if focus_mode:
                self.signals.status_updated.emit("Focus mode started - 25 min session")
            else:
                self.signals.status_updated.emit("Timer started - Scan fingerprint to stop")
            
            self.ui.start_button.setEnabled(False)
            self.ui.stop_button.setEnabled(True)
            print(f"DEBUG: Timer started successfully, timer_running: {self.timer_running}")
        else:
            print("DEBUG: Timer already running, cannot start again")

    def stop_timer(self):
        """Stop the timer"""
        if self.timer_running:
            elapsed = self.timer.stop()
            self.timer_running = False
            
            if self.timer.focus_mode:
                stats = self.timer.get_session_stats()
                message = f"Focus session stopped!\nSessions completed: {stats['sessions_completed']}\nTotal focus time: {self.timer.format_time(stats['total_focus_time'])}"
                QMessageBox.information(self.ui, "Session Summary", message)
                
                # Save session data to storage
                if self.storage and stats['sessions_completed'] > 0:
                    self.storage.add_session(
                        stats['total_focus_time'],
                        stats['total_break_time'],
                        completed=True
                    )
                
                self.signals.status_updated.emit("Focus session stopped")
            else:
                self.signals.status_updated.emit(f"Timer stopped - Total time: {self.timer.format_time(elapsed)}")
            
            self.ui.start_button.setEnabled(True)
            self.ui.stop_button.setEnabled(False)

    def reset_timer(self):
        """Reset the timer"""
        self.timer.reset()
        self.timer_running = False
        self.signals.status_updated.emit("Timer reset - Ready to start")
        self.ui.start_button.setEnabled(True)
        self.ui.stop_button.setEnabled(False)

    def toggle_focus_mode(self):
        """Toggle between normal timer and focus mode"""
        if self.timer_running:
            QMessageBox.warning(self.ui, "Warning", "Please stop the timer before changing modes")
            self.ui.focus_mode_button.setChecked(not self.ui.focus_mode_button.isChecked())
            return
        
        if self.ui.focus_mode_button.isChecked():
            self.signals.status_updated.emit("Focus mode enabled - 25 min work / 5 min break")
        else:
            self.signals.status_updated.emit("Normal timer mode enabled")

    def fingerprint_listener(self):
        """Background thread for fingerprint scanning"""
        print("DEBUG: Fingerprint listener started")
        while True:
            try:
                print("DEBUG: Scanning for fingerprint...")
                matched, msg = verify_fingerprint()
                print(f"DEBUG: Fingerprint result - matched: {matched}, msg: {msg}")
                
                if matched:
                    print(f"DEBUG: Fingerprint matched! timer_running: {self.timer_running}")
                    if not self.timer_running:
                        # Start timer on fingerprint match
                        print("DEBUG: Starting timer via fingerprint...")
                        self.signals.status_updated.emit("Fingerprint matched! Starting timer...")
                        self.signals.controls_enabled.emit(True)
                        # Always start timer on fingerprint match
                        self.start_timer()
                    else:
                        # Stop timer on fingerprint match
                        print("DEBUG: Stopping timer via fingerprint...")
                        self.stop_timer()
                else:
                    if "failed" in msg.lower():
                        self.signals.status_updated.emit("Fingerprint scan failed - Try again")
                    else:
                        self.signals.status_updated.emit(msg)
                
                time.sleep(1.5)  # Delay before next scan
                
            except Exception as e:
                print(f"DEBUG: Error in fingerprint listener: {e}")
                self.signals.status_updated.emit(f"Error: {str(e)}")
                time.sleep(2)

    def update_ui(self):
        """Update UI elements"""
        # Timer state is now handled by the circular timer itself
        pass

    def update_statistics(self):
        """Update session statistics in the UI"""
        # Get stats from storage for persistent data
        storage_stats = self.storage.get_session_stats()
        
        # Also get current session stats
        if hasattr(self.timer, 'get_session_stats'):
            current_stats = self.timer.get_session_stats()
            # Combine storage and current session data
            total_sessions = storage_stats['total_sessions'] + current_stats['sessions_completed']
            total_focus = storage_stats['total_focus_time'] + current_stats['total_focus_time']
            
            self.ui.update_statistics(
                total_sessions,
                self.timer.format_time(total_focus)
            )

    def run(self):
        sys.exit(self.app.exec_())

if __name__ == "__main__":
    TimeTrackerApp().run()
