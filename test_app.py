#!/usr/bin/env python3
"""
Simple test script for the Fingerprint Time Tracker
This script tests the basic functionality without requiring fingerprint hardware
"""

import sys
from PyQt5.QtWidgets import QApplication
from ui import TimeTrackerUI
from timer import TimerManager

def test_ui():
    """Test the UI components"""
    app = QApplication(sys.argv)
    
    # Create UI
    ui = TimeTrackerUI()
    ui.show()
    
    # Test timer manager
    def timer_callback(time_str, target_time=0, mode="normal"):
        print(f"Timer update: {time_str}, Target: {target_time}, Mode: {mode}")
        ui.update_circular_timer(time_str, target_time, mode)
    
    timer = TimerManager(timer_callback)
    
    # Connect buttons for testing
    ui.start_button.clicked.connect(lambda: timer.start(ui.focus_mode_button.isChecked()))
    ui.stop_button.clicked.connect(timer.stop)
    ui.reset_button.clicked.connect(timer.reset)
    
    # Enable controls for testing
    ui.enable_controls(True)
    
    print("UI Test: Application window should be visible")
    print("Test the buttons and focus mode toggle")
    print("Close the window to exit")
    
    return app.exec_()

if __name__ == "__main__":
    try:
        test_ui()
    except Exception as e:
        print(f"Error during testing: {e}")
        import traceback
        traceback.print_exc() 