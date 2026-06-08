# AR Virtual Keyboard
A futuristic, touchless augmented reality keyboard using Python, Computer Vision, and Speech Recognition. 

## Features
- **Global OS Typing:** Uses `pyautogui` to inject keystrokes directly into your operating system. You can type into any window, browser tab, or application seamlessly.
- **Pinch-to-Click:** Highly accurate gesture detection. Pinch your index finger and thumb together to register a keystroke, preventing accidental typing.
- **Predictive Text:** Real-time word suggestions powered by a fast, native prediction engine. Click a suggestion to autocomplete your current word instantly.
- **Hybrid Voice Input:** Speak while you type. A background thread processes speech recognition without interrupting the video feed.

## Requirements
- **Python Version:** Python 3.9 through Python 3.12 are fully supported.
- A working webcam and microphone.

## Setup and Usage

Follow these steps to set up and run the AR Virtual Keyboard:

1. **Clone the repository:**
```bash
git clone https://github.com/prxcode/ar-keyboard.git
cd ar-keyboard
```

2. **Create and activate a virtual environment:**
- **Windows:**
  ```bash
  python -m venv venv
  venv\Scripts\activate
  ```
- **macOS/Linux:**
  ```bash
  python3 -m venv venv
  source venv/bin/activate
  ```

3. **Install the dependencies:**
```bash
pip install -r requirements.txt
```
*(Note for Windows users: If you encounter issues installing `PyAudio`, make sure you have the required build tools or download the precompiled wheel from PyPI.)*

4. **Start the application:**
```bash
python main.py
```
2. The webcam feed will open, displaying the AR keyboard overlay.
3. Click on the window or tab where you want to type (e.g., a Notepad window or a browser search bar).
4. Look at the AR interface and move your index finger to hover over the virtual keys.
5. Bring your thumb to your index finger (pinch gesture) to click a key. The key will be typed directly into your active window.
6. Speak clearly into your microphone at any time; the text will be recognized and typed out automatically.
7. Press `ESC` in the AR Keyboard window to exit.

## Structure

- `main.py`: Entry point. Manages the webcam feed, MediaPipe hand tracking, and global typing orchestration.
- `keyboard_engine.py`: Defines the virtual QWERTY layout, drawing logic, and bounding box collision detection.
- `predictive_text.py`: Handles word completion algorithms.
- `voice_handler.py`: Background thread integration for speech-to-text.
- `requirements.txt`: Project dependencies.
