import json
import os
from datetime import datetime

class StorageManager:
    def __init__(self, filename="timer_data.json"):
        self.filename = filename
        self.data = self.load_data()
    
    def load_data(self):
        """Load data from file or create default structure"""
        default_data = {
            "sessions": [],
            "total_focus_time": 0,
            "total_break_time": 0,
            "total_sessions": 0,
            "last_session_date": None,
            "preferences": {
                "focus_duration": 1500,  # 25 minutes in seconds
                "break_duration": 300,   # 5 minutes in seconds
                "auto_start_focus": False,
                "dark_mode": True
            }
        }
        
        try:
            if os.path.exists(self.filename):
                with open(self.filename, 'r') as f:
                    loaded_data = json.load(f)
                    # Merge with default data to handle missing fields
                    for key, value in default_data.items():
                        if key not in loaded_data:
                            loaded_data[key] = value
                    return loaded_data
            else:
                return default_data
        except Exception as e:
            print(f"Error loading data: {e}")
            return default_data
    
    def save_data(self):
        """Save data to file"""
        try:
            with open(self.filename, 'w') as f:
                json.dump(self.data, f, indent=2)
        except Exception as e:
            print(f"Error saving data: {e}")
    
    def add_session(self, focus_time, break_time, completed=True):
        """Add a new session to the history"""
        session = {
            "date": datetime.now().isoformat(),
            "focus_time": focus_time,
            "break_time": break_time,
            "completed": completed,
            "total_time": focus_time + break_time
        }
        
        self.data["sessions"].append(session)
        self.data["total_focus_time"] += focus_time
        self.data["total_break_time"] += break_time
        if completed:
            self.data["total_sessions"] += 1
        
        self.data["last_session_date"] = datetime.now().isoformat()
        self.save_data()
    
    def get_session_stats(self):
        """Get overall session statistics"""
        return {
            "total_sessions": self.data["total_sessions"],
            "total_focus_time": self.data["total_focus_time"],
            "total_break_time": self.data["total_break_time"],
            "last_session_date": self.data["last_session_date"]
        }
    
    def get_recent_sessions(self, count=10):
        """Get recent session history"""
        return self.data["sessions"][-count:] if self.data["sessions"] else []
    
    def update_preferences(self, **kwargs):
        """Update user preferences"""
        for key, value in kwargs.items():
            if key in self.data["preferences"]:
                self.data["preferences"][key] = value
        self.save_data()
    
    def get_preferences(self):
        """Get current user preferences"""
        return self.data["preferences"].copy()
    
    def reset_all_data(self):
        """Reset all stored data"""
        self.data = {
            "sessions": [],
            "total_focus_time": 0,
            "total_break_time": 0,
            "total_sessions": 0,
            "last_session_date": None,
            "preferences": self.data["preferences"]  # Keep preferences
        }
        self.save_data()
    
    def export_data(self, filename=None):
        """Export data to a file"""
        if filename is None:
            filename = f"timer_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        
        try:
            with open(filename, 'w') as f:
                json.dump(self.data, f, indent=2)
            return filename
        except Exception as e:
            print(f"Error exporting data: {e}")
            return None
