# AI-Based Hand Gesture to Text Conversion System

## Overview
This is a real-time hand gesture recognition system that converts predefined hand gestures into text using Computer Vision and MediaPipe's hand landmark detection.

## Features
- ✅ Real-time hand gesture recognition
- ✅ No special hardware required (works with standard webcam)
- ✅ Rule-based gesture mapping (no training required)
- ✅ Recognizes multiple gestures:
  - **STOP**: All 5 fingers raised
  - **YES**: Index finger only raised
  - **NO**: Closed fist (no fingers raised)
  - **HELP**: Similar to STOP (5 fingers)

## System Requirements

### Hardware
- Processor: Intel Core Duo 2.0 GHz or higher
- RAM: Minimum 1 GB
- Storage: 20 GB free space
- Camera: Built-in or USB webcam

### Software
- Python 3.12 or compatible version
- Windows 10 or higher
- Required Libraries:
  - OpenCV (opencv-python)
  - MediaPipe
  - NumPy

## Installation

### 1. Clone or Download the Project
Download all files to your local directory.

### 2. Create Virtual Environment
```bash
py -3.12 -m venv venv
```

### 3. Activate Virtual Environment
```bash
venv\Scripts\activate
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

### 5. Download Model File
The `hand_landmarker.task` model file should already be present. If not, it will be automatically downloaded when you run the script.

## Usage

### Running the Application
```bash
python main.py
```

Or with the virtual environment:
```bash
venv\Scripts\python main.py
```

### Controls
- **ESC key**: Exit the application
- The camera window will display:
  - Your video feed with hand landmarks
  - Detected gesture status at the bottom
  - Application title at the top

## How It Works

### 1. Hand Detection
Uses MediaPipe's Hand Landmarker to detect 21 hand landmarks in real-time.

### 2. Finger State Analysis
- Analyzes the position of finger tips relative to their joints
- Determines which fingers are raised or folded

### 3. Gesture Classification
- Counts the number of raised fingers
- Matches the pattern with predefined gesture rules
- Displays the corresponding text

### 4. Visual Feedback
- Green circles: Hand landmarks
- Red lines: Hand connections
- Bottom bar: Current gesture status

## Technical Architecture

```
Camera Input → Hand Detection → Landmark Extraction → 
Finger Analysis → Gesture Matching → Text Display
```

## Gesture Rules

| Gesture | Finger Pattern | Description |
|---------|---------------|-------------|
| STOP | 5 fingers up | All fingers extended |
| YES | 1 finger up (index) | Only index finger raised |
| NO | 0 fingers up | Closed fist |
| HELP | 5 fingers up | Same as STOP |

## Project Structure

```
Hand Gesture/
│
├── main.py                    # Main application code
├── requirements.txt           # Python dependencies
├── hand_landmarker.task      # MediaPipe model file
├── README.md                 # This file
├── debug.py                  # Debugging script
└── venv/                     # Virtual environment (created during setup)
```

## Key Components

### HandGestureSystem Class
- **`__init__()`**: Initializes MediaPipe hand detector
- **`count_fingers()`**: Analyzes hand landmarks to count raised fingers
- **`determine_gesture()`**: Maps finger patterns to gesture names
- **`run()`**: Main loop for camera capture and processing

## Advantages

✅ **Real-time Performance**: Instant gesture recognition  
✅ **Cost-Effective**: Uses only a standard webcam  
✅ **Easy to Implement**: Rule-based system, no training required  
✅ **High Accuracy**: Reliable under normal lighting conditions  
✅ **Privacy-Focused**: No data storage or recording  

## Limitations

⚠️ Works only for predefined gestures  
⚠️ Sensitive to lighting conditions  
⚠️ Requires clear hand visibility  
⚠️ Single-hand support by default  

## Future Enhancements

1. **Additional Gestures**: Expand gesture vocabulary
2. **Text-to-Speech**: Convert recognized text to audio
3. **Multi-Hand Support**: Recognize gestures from both hands
4. **Gesture History**: Log and save recognized gestures
5. **Deep Learning**: Implement ML-based gesture recognition
6. **Mobile App**: Port to Android/iOS
7. **Web Interface**: ✅ Implemented browser-based version using Streamlit (see `app.py`)

## Troubleshooting

### Camera Not Opening
- Ensure your webcam is connected and not being used by another application
- Try changing the camera index in code: `cv2.VideoCapture(0)` to `cv2.VideoCapture(1)`

### Poor Detection
- Ensure good lighting conditions
- Keep hand within camera frame
- Maintain appropriate distance from camera

### Module Import Errors
- Ensure virtual environment is activated
- Reinstall dependencies: `pip install -r requirements.txt`

## Applications

- 🦾 Assistive technology for speech/hearing impaired
- 💻 Human-computer interaction
- 🏠 Smart home control systems
- 📚 Educational tools
- ♿ Accessibility solutions

## Academic Use

This project is suitable for:
- Computer Vision course projects
- Machine Learning demonstrations
- Human-Computer Interaction research
- Accessibility technology studies

## License

This project is created for educational and demonstration purposes.

## Contact & Support

For issues or questions about this project, please refer to the code comments or documentation.

---

**Developed as part of College Project - NexPlan Hand Gesture System**
