import time
import threading

class TimerManager:
    def __init__(self, update_callback, storage_manager=None):
        self.running = False
        self.start_time = None
        self.elapsed_time = 0
        self.update_callback = update_callback
        self._thread = None
        self.storage_manager = storage_manager
        
        # Focus mode settings
        self.focus_mode = False
        self.focus_duration = 25 * 60  # 25 minutes in seconds
        self.break_duration = 5 * 60   # 5 minutes in seconds
        self.is_focus_session = True    # True for focus, False for break
        
        # Session tracking
        self.session_count = 0
        self.total_focus_time = 0
        self.total_break_time = 0
        
        # Load preferences from storage if available
        if self.storage_manager:
            prefs = self.storage_manager.get_preferences()
            self.focus_duration = prefs.get('focus_duration', 25 * 60)
            self.break_duration = prefs.get('break_duration', 5 * 60)

    def _run(self):
        print("DEBUG: Timer run loop started")
        while self.running:
            time.sleep(1)
            self.elapsed_time = time.time() - self.start_time
            print(f"DEBUG: Timer update - elapsed: {self.elapsed_time}, focus_mode: {self.focus_mode}")
            
            if self.focus_mode:
                self._handle_focus_mode()
            else:
                print(f"DEBUG: Sending normal timer update: {self.format_time(self.elapsed_time)}")
                self.update_callback(self.format_time(self.elapsed_time), 0, "normal")
        print("DEBUG: Timer run loop ended")

    def _handle_focus_mode(self):
        if self.is_focus_session:
            # Focus session
            remaining = self.focus_duration - self.elapsed_time
            if remaining <= 0:
                # Focus session complete, switch to break
                self._switch_to_break()
                return
            self.update_callback(self.format_time(remaining), self.focus_duration, "focus")
        else:
            # Break session
            remaining = self.break_duration - self.elapsed_time
            if remaining <= 0:
                # Break complete, switch to focus
                self._switch_to_focus()
                return
            self.update_callback(self.format_time(remaining), self.break_duration, "break")

    def _switch_to_break(self):
        self.is_focus_session = False
        self.session_count += 1
        self.total_focus_time += self.focus_duration
        self.elapsed_time = 0
        self.start_time = time.time()
        # Notify UI about session change
        if hasattr(self.update_callback, '__call__'):
            self.update_callback("00:00", self.break_duration, "break")

    def _switch_to_focus(self):
        self.is_focus_session = True
        self.total_break_time += self.break_duration
        self.elapsed_time = 0
        self.start_time = time.time()
        # Notify UI about session change
        if hasattr(self.update_callback, '__call__'):
            self.update_callback("00:00", self.focus_duration, "focus")

    def start(self, focus_mode=False):
        print(f"DEBUG: TimerManager.start called with focus_mode: {focus_mode}")
        if not self.running:
            print("DEBUG: Starting timer...")
            self.running = True
            self.focus_mode = focus_mode
            self.start_time = time.time()
            self.elapsed_time = 0
            
            if focus_mode:
                self.is_focus_session = True
                self.session_count = 0
                self.total_focus_time = 0
                self.total_break_time = 0
                print("DEBUG: Focus mode initialized")
            
            self._thread = threading.Thread(target=self._run, daemon=True)
            self._thread.start()
            print("DEBUG: Timer thread started")
        else:
            print("DEBUG: Timer already running, cannot start again")

    def stop(self):
        if self.running:
            self.running = False
            
            # Calculate final times
            if self.focus_mode:
                if self.is_focus_session:
                    self.total_focus_time += self.elapsed_time
                else:
                    self.total_break_time += self.elapsed_time
            
            return self.elapsed_time
        return 0

    def reset(self):
        was_running = self.running
        if was_running:
            self.stop()
        
        self.elapsed_time = 0
        self.start_time = None
        self.focus_mode = False
        self.is_focus_session = True
        self.session_count = 0
        self.total_focus_time = 0
        self.total_break_time = 0
        
        # Update UI
        self.update_callback("00:00", 0, "reset")
        
        if was_running:
            self.start()

    def get_session_stats(self):
        return {
            'sessions_completed': self.session_count,
            'total_focus_time': self.total_focus_time,
            'total_break_time': self.total_break_time,
            'current_mode': 'focus' if self.is_focus_session else 'break'
        }

    @staticmethod
    def format_time(seconds):
        hrs = int(seconds // 3600)
        mins = int((seconds % 3600) // 60)
        secs = int(seconds % 60)
        return f"{hrs:02}:{mins:02}:{secs:02}"
