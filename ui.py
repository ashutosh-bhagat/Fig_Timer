from PyQt5.QtWidgets import (QApplication, QWidget, QLabel, QPushButton, 
                             QVBoxLayout, QHBoxLayout, QFrame)
from PyQt5.QtGui import QFont, QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QTimer, QRect, QPoint
import sys

class CircularTimer(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedSize(300, 300)
        self.progress = 0  # 0 to 1
        self.target_time = 0  # Total time in seconds
        self.current_time = 0  # Current elapsed time in seconds
        self.is_running = False
        self.mode = "normal"  # Initialize mode
        
        # Colors
        self.bg_color = QColor(30, 30, 30)
        self.progress_color = QColor(0, 150, 255)
        self.progress_bg_color = QColor(50, 50, 50)
        self.text_color = QColor(255, 255, 255)
        
        # Animation properties
        self.animation_timer = QTimer()
        self.animation_timer.timeout.connect(self.update_animation)
        self.animation_timer.start(50)  # Update every 50ms for smooth animation
        
    def update_animation(self):
        """Update animation state"""
        if self.is_running:
            self.update()
        
    def set_time(self, current, total, mode="normal"):
        print(f"DEBUG: CircularTimer.set_time called - current: {current}, total: {total}, mode: {mode}")
        self.current_time = current
        self.target_time = total
        self.mode = mode
        
        if total > 0:
            self.progress = current / total
        else:
            self.progress = 0
            
        # Update colors based on mode
        if mode == "focus":
            self.progress_color = QColor(0, 255, 136)  # Green for focus
        elif mode == "break":
            self.progress_color = QColor(255, 107, 107)  # Red for break
        elif mode == "reset":
            self.progress_color = QColor(0, 150, 255)  # Blue for normal
            self.is_running = False
        else:
            self.progress_color = QColor(0, 150, 255)  # Blue for normal
            self.is_running = True
            
        print(f"DEBUG: CircularTimer updated - progress: {self.progress}, is_running: {self.is_running}")
        self.update()
        
    def paintEvent(self, event):
        painter = QPainter(self)
        try:
            painter.setRenderHint(QPainter.Antialiasing)
            
            # Calculate center and radius
            center = QPoint(self.width() // 2, self.height() // 2)
            radius = min(self.width(), self.height()) // 2 - 20
        
            # Draw background circle
            painter.setPen(QPen(self.bg_color, 8, Qt.SolidLine))
            painter.setBrush(self.bg_color)
            painter.drawEllipse(center, radius, radius)
            
            # Draw progress background
            painter.setPen(QPen(self.progress_bg_color, 8, Qt.SolidLine))
            painter.drawEllipse(center, radius, radius)
            
            # Draw progress arc
            if self.progress > 0:
                painter.setPen(QPen(self.progress_color, 8, Qt.SolidLine))
                painter.setBrush(Qt.NoBrush)
                
                # Calculate angles
                start_angle = -90 * 16  # Start from top (-90 degrees)
                span_angle = int(self.progress * 360 * 16)  # Convert to 1/16th degrees
                
                painter.drawArc(center.x() - radius, center.y() - radius, 
                               radius * 2, radius * 2, start_angle, span_angle)
            
            # Draw center text
            painter.setPen(self.text_color)
            font = QFont("Segoe UI", 16, QFont.Bold)
            painter.setFont(font)
            
            # Format time display
            if self.target_time > 0:
                remaining = max(0, self.target_time - self.current_time)
                time_str = self.format_time(remaining)
            else:
                time_str = self.format_time(self.current_time)
                
            # Split time into lines for better display
            time_parts = time_str.split(':')
            if len(time_parts) == 3:
                hours, minutes, seconds = time_parts
                if hours == '00':
                    time_display = f"{minutes}:{seconds}"
                else:
                    time_display = f"{hours}:{minutes}:{seconds}"
            else:
                time_display = time_str
                
            # Draw time text
            painter.drawText(self.rect(), Qt.AlignCenter, time_display)
            
            # Draw status text below (moved closer to avoid overlap)
            status_font = QFont("Segoe UI", 10)
            painter.setFont(status_font)
            status_color = QColor(200, 200, 200)
            painter.setPen(status_color)
            
            if self.target_time > 0:
                if self.mode == "focus":
                    status = "Focus Session"
                elif self.mode == "break":
                    status = "Break Time"
                else:
                    status = "Session"
            else:
                status = "Timer Running" if self.is_running else "Ready"
                
            # Create rectangle for status text (closer to circle)
            status_rect = QRect(center.x() - 100, center.y() + radius + 15, 200, 20)
            painter.drawText(status_rect, Qt.AlignCenter, status)
            
            # Draw progress percentage for focus mode (closer to status)
            if self.target_time > 0 and self.progress > 0:
                percentage = int((1 - self.progress) * 100)
                percentage_font = QFont("Segoe UI", 8)
                painter.setFont(percentage_font)
                percentage_color = QColor(150, 150, 150)
                painter.setPen(percentage_color)
                
                # Create rectangle for percentage text (closer to status)
                percentage_rect = QRect(center.x() - 100, center.y() + radius + 35, 200, 20)
                painter.drawText(percentage_rect, Qt.AlignCenter, f"{percentage}% remaining")
        
        except Exception as e:
            print(f"Error in paintEvent: {e}")
        finally:
            painter.end()
    
    @staticmethod
    def format_time(seconds):
        hrs = int(seconds // 3600)
        mins = int((seconds % 3600) // 60)
        secs = int(seconds % 60)
        return f"{hrs:02}:{mins:02}:{secs:02}"

class ModernButton(QPushButton):
    def __init__(self, text, parent=None):
        super().__init__(text, parent)
        self.setFixedSize(120, 40)
        self.setFont(QFont("Segoe UI", 10, QFont.Bold))
        self.setCursor(Qt.PointingHandCursor)
        
        # Style
        self.setStyleSheet("""
            QPushButton {
                background-color: #2d2d2d;
                border: 2px solid #404040;
                border-radius: 20px;
                color: white;
                padding: 8px;
            }
            QPushButton:hover {
                background-color: #404040;
                border-color: #606060;
            }
            QPushButton:pressed {
                background-color: #1a1a1a;
                border-color: #303030;
            }
        """)

class TimeTrackerUI(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Fingerprint Time Tracker")
        self.setGeometry(500, 200, 500, 600)
        self.setFixedSize(500, 600)
        
        # Set dark theme
        self.setStyleSheet("""
            QWidget {
                background-color: #1e1e1e;
                color: white;
            }
            QLabel {
                color: white;
            }
        """)
        
        # Create circular timer
        self.circular_timer = CircularTimer()
        
        # Status label with better styling
        self.status_label = QLabel("Waiting for fingerprint...")
        self.status_label.setAlignment(Qt.AlignCenter)
        self.status_label.setFont(QFont("Segoe UI", 12))
        self.status_label.setStyleSheet("""
            QLabel {
                color: #00aaff;
                padding: 10px;
                background-color: #2a2a2a;
                border-radius: 15px;
                border: 1px solid #404040;
            }
        """)
        
        # Control buttons
        self.start_button = ModernButton("Start")
        self.stop_button = ModernButton("Stop")
        self.reset_button = ModernButton("Reset")
        
        # Test button for debugging
        self.test_button = ModernButton("Test Timer")
        self.test_button.setStyleSheet("""
            QPushButton {
                background-color: #ff6b6b;
                border: 2px solid #ff5252;
                border-radius: 20px;
                color: white;
                padding: 8px;
            }
            QPushButton:hover {
                background-color: #ff5252;
                border-color: #ff4444;
            }
        """)
        
        # Focus mode toggle button
        self.focus_mode_button = ModernButton("Focus Mode")
        self.focus_mode_button.setCheckable(True)
        self.focus_mode_button.setStyleSheet("""
            QPushButton {
                background-color: #2d2d2d;
                border: 2px solid #404040;
                border-radius: 20px;
                color: white;
                padding: 8px;
            }
            QPushButton:checked {
                background-color: #00aaff;
                border-color: #0088cc;
                color: white;
            }
            QPushButton:hover {
                background-color: #404040;
                border-color: #606060;
            }
            QPushButton:checked:hover {
                background-color: #0088cc;
                border-color: #006699;
            }
        """)
        
        # Button layout with proper spacing
        button_layout = QHBoxLayout()
        button_layout.setSpacing(15)
        button_layout.addWidget(self.start_button)
        button_layout.addWidget(self.stop_button)
        button_layout.addWidget(self.reset_button)
        button_layout.addWidget(self.test_button)
        
        # Focus mode button in separate row with proper spacing
        focus_layout = QHBoxLayout()
        focus_layout.setSpacing(10)
        focus_layout.addStretch()
        focus_layout.addWidget(self.focus_mode_button)
        focus_layout.addStretch()
        
        # Main layout
        layout = QVBoxLayout()
        layout.setSpacing(25)
        layout.setContentsMargins(40, 40, 40, 40)
        
        # Title
        title_label = QLabel("Fingerprint Time Tracker")
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setFont(QFont("Segoe UI", 18, QFont.Bold))
        title_label.setStyleSheet("color: #00aaff; margin-bottom: 20px;")
        
        layout.addWidget(title_label)
        
        # Circular timer with proper spacing
        layout.addWidget(self.circular_timer, alignment=Qt.AlignCenter)
        layout.addSpacing(20)
        
        # Status label
        layout.addWidget(self.status_label)
        layout.addSpacing(20)
        
        # Control buttons
        layout.addLayout(button_layout)
        layout.addSpacing(15)
        
        # Focus mode button
        layout.addLayout(focus_layout)
        layout.addSpacing(20)
        
        # Session statistics
        self.stats_frame = QFrame()
        self.stats_frame.setStyleSheet("""
            QFrame {
                background-color: #2a2a2a;
                border-radius: 15px;
                border: 1px solid #404040;
                padding: 20px;
                margin: 10px;
            }
        """)
        
        stats_layout = QVBoxLayout()
        stats_layout.setSpacing(10)
        
        self.stats_label = QLabel("Session Statistics")
        self.stats_label.setAlignment(Qt.AlignCenter)
        self.stats_label.setFont(QFont("Segoe UI", 12, QFont.Bold))
        self.stats_label.setStyleSheet("color: #00aaff; margin-bottom: 10px;")
        
        self.sessions_label = QLabel("Sessions: 0")
        self.sessions_label.setAlignment(Qt.AlignCenter)
        self.sessions_label.setFont(QFont("Segoe UI", 10))
        
        self.total_focus_label = QLabel("Total Focus: 00:00:00")
        self.total_focus_label.setAlignment(Qt.AlignCenter)
        self.total_focus_label.setFont(QFont("Segoe UI", 10))
        
        stats_layout.addWidget(self.stats_label)
        stats_layout.addWidget(self.sessions_label)
        stats_layout.addWidget(self.total_focus_label)
        self.stats_frame.setLayout(stats_layout)
        
        layout.addWidget(self.stats_frame)
        
        # Add some spacing at the bottom
        layout.addStretch()
        
        self.setLayout(layout)
        
        # Connect buttons
        self.start_button.clicked.connect(self.on_start_clicked)
        self.stop_button.clicked.connect(self.on_stop_clicked)
        self.reset_button.clicked.connect(self.on_reset_clicked)
        
        # Initially disable buttons until fingerprint is verified
        self.start_button.setEnabled(False)
        self.stop_button.setEnabled(False)
        self.reset_button.setEnabled(False)

    def on_start_clicked(self):
        # This will be connected to the timer manager
        pass
        
    def on_stop_clicked(self):
        # This will be connected to the timer manager
        pass
        
    def on_reset_clicked(self):
        # This will be connected to the timer manager
        pass

    def on_test_clicked(self):
        """Test timer functionality manually"""
        print("DEBUG: Test button clicked")
        # Simulate a timer update
        self.update_circular_timer("00:01:30", 0, "normal")
        self.update_status("Test: Timer updated to 1:30")

    def update_status(self, text):
        self.status_label.setText(text)
        
        # Update status color based on message
        if "matched" in text.lower() and "started" in text.lower():
            self.status_label.setStyleSheet("""
                QLabel {
                    color: #00ff88;
                    padding: 10px;
                    background-color: #2a2a2a;
                    border-radius: 15px;
                    border: 1px solid #404040;
                }
            """)
        elif "stopped" in text.lower():
            self.status_label.setStyleSheet("""
                QLabel {
                    color: #ff6b6b;
                    padding: 10px;
                    background-color: #2a2a2a;
                    border-radius: 15px;
                    border: 1px solid #404040;
                }
            """)
        else:
            self.status_label.setStyleSheet("""
                QLabel {
                    color: #00aaff;
                    padding: 10px;
                    background-color: #2a2a2a;
                    border-radius: 15px;
                    border: 1px solid #404040;
                }
            """)

    def update_timer(self, time_str):
        # Parse time string and update circular timer
        try:
            time_parts = time_str.split(':')
            if len(time_parts) == 3:
                hours, minutes, seconds = map(int, time_parts)
                total_seconds = hours * 3600 + minutes * 60 + seconds
                self.circular_timer.set_time(total_seconds, 0, "normal")  # No target time for now
        except:
            pass

    def update_circular_timer(self, time_str, target_time, mode):
        """Update circular timer with mode information"""
        print(f"DEBUG: UI update_circular_timer called - time: {time_str}, target: {target_time}, mode: {mode}")
        try:
            time_parts = time_str.split(':')
            if len(time_parts) == 3:
                hours, minutes, seconds = map(int, time_parts)
                total_seconds = hours * 3600 + minutes * 60 + seconds
                print(f"DEBUG: Setting circular timer - seconds: {total_seconds}, target: {target_time}, mode: {mode}")
                self.circular_timer.set_time(total_seconds, target_time, mode)
        except Exception as e:
            print(f"DEBUG: Error updating circular timer: {e}")

    def enable_controls(self, enabled=True):
        self.start_button.setEnabled(enabled)
        self.stop_button.setEnabled(enabled)
        self.reset_button.setEnabled(enabled)

    def update_statistics(self, sessions, total_focus_time):
        """Update session statistics display"""
        self.sessions_label.setText(f"Sessions: {sessions}")
        self.total_focus_label.setText(f"Total Focus: {total_focus_time}")

def launch_ui():
    app = QApplication(sys.argv)
    
    # Set application-wide dark theme
    app.setStyle('Fusion')
    
    window = TimeTrackerUI()
    window.show()
    sys.exit(app.exec_())
