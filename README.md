# Fingerprint Time Tracker - Enhanced Edition

A modern, dark-mode timer application that uses your laptop's fingerprint sensor to start and stop timing sessions. Features a beautiful circular timer interface and focus mode for productivity.

## ✨ Features

### 🎨 Modern Dark Mode UI
- Sleek dark theme with blue accents
- Circular timer with smooth animations
- Professional button design with hover effects
- Responsive layout with proper spacing

### ⏱️ Enhanced Timer
- **Normal Mode**: Free-form timing with fingerprint control
- **Focus Mode**: 25-minute work sessions with 5-minute breaks
- Circular progress visualization
- Color-coded sessions (Green for focus, Red for break, Blue for normal)

### 🔐 Fingerprint Integration
- Seamless fingerprint scanning to start/stop timer
- Automatic session management
- Secure biometric authentication

### 📊 Session Statistics
- Track completed focus sessions
- Total focus time accumulation
- Session history persistence
- Data export capabilities

### 💾 Data Persistence
- Automatic session saving
- User preferences storage
- Cross-session data retention
- JSON-based data format

## 🚀 Installation

1. **Install Python Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Application**:
   ```bash
   python main.pyw
   ```
   
   Or use the batch file:
   ```bash
   start_app.bat
   ```

## 🎯 Usage

### Basic Timer Mode
1. Launch the application
2. Scan your fingerprint to start timing
3. Scan again to stop and see total time
4. Use Start/Stop buttons for manual control

### Focus Mode
1. Click "Focus Mode" button to enable
2. Start a session - automatically runs 25-minute work periods
3. Automatic 5-minute breaks between sessions
4. Track your productivity with session statistics

### Controls
- **Start**: Begin timing session
- **Stop**: End current session
- **Reset**: Clear timer and statistics
- **Focus Mode**: Toggle between normal and focus modes

## 🔧 Technical Details

### Architecture
- **UI Layer**: PyQt5-based modern interface
- **Timer Engine**: Threaded timer with focus mode support
- **Biometric**: Windows Biometric Framework integration
- **Storage**: JSON-based persistent data storage

### Files Structure
```
├── main.pyw          # Main application entry point
├── ui.py            # Modern dark mode UI components
├── timer.py         # Timer engine with focus mode
├── biometric.py     # Fingerprint authentication
├── storage.py       # Data persistence layer
├── requirements.txt # Python dependencies
└── start_app.bat   # Windows launcher script
```

### Customization
- Modify `timer.py` to adjust focus/break durations
- Update colors in `ui.py` for different themes
- Extend `storage.py` for additional data fields

## 🎨 UI Components

### Circular Timer
- 300x300 pixel circular display
- Progress arc visualization
- Time display in center
- Status indicators below

### Color Scheme
- **Background**: Dark gray (#1e1e1e)
- **Accents**: Blue (#00aaff)
- **Focus**: Green (#00ff88)
- **Break**: Red (#ff6b6b)
- **Text**: White (#ffffff)

## 🔮 Future Enhancements

- [ ] Customizable session durations
- [ ] Multiple timer profiles
- [ ] Desktop notifications
- [ ] Data visualization charts
- [ ] Cloud sync capabilities
- [ ] Mobile companion app

## 🐛 Troubleshooting

### Common Issues
1. **PyQt5 not found**: Install with `pip install PyQt5`
2. **Fingerprint not working**: Ensure Windows Hello is enabled
3. **App won't start**: Check Python installation and dependencies

### System Requirements
- Windows 10/11 with fingerprint sensor
- Python 3.7+
- PyQt5 library
- Windows Biometric Framework

## 📝 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Feel free to submit issues, feature requests, or pull requests to enhance the application further.

---

**Enjoy your productive timing sessions! 🚀** 