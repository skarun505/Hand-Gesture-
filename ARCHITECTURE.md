# System Architecture Diagrams

## 1. High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    USER INTERACTION LAYER                       │
│                                                                 │
│  ┌──────────────┐         ┌──────────────┐                    │
│  │   Camera     │────────▶│  Display     │                    │
│  │   Input      │         │  Window      │                    │
│  └──────────────┘         └──────────────┘                    │
│         │                         ▲                            │
└─────────┼─────────────────────────┼────────────────────────────┘
          │                         │
          ▼                         │
┌─────────────────────────────────────────────────────────────────┐
│                  PROCESSING LAYER                               │
│                                                                 │
│  ┌──────────────┐    ┌──────────────┐    ┌──────────────┐    │
│  │   OpenCV     │───▶│  MediaPipe   │───▶│   Gesture    │    │
│  │   Capture    │    │   Hands      │    │   Analysis   │    │
│  └──────────────┘    └──────────────┘    └──────────────┘    │
│                             │                     │            │
└─────────────────────────────┼─────────────────────┼────────────┘
                              │                     │
                              ▼                     ▼
┌─────────────────────────────────────────────────────────────────┐
│                     DATA LAYER                                  │
│                                                                 │
│  ┌──────────────┐         ┌──────────────┐                    │
│  │  Hand Model  │         │  Gesture     │                    │
│  │  (7.5 MB)    │         │  Rules       │                    │
│  └──────────────┘         └──────────────┘                    │
└─────────────────────────────────────────────────────────────────┘
```

## 2. Data Flow Diagram

```
START
  │
  ▼
┌─────────────────┐
│  Initialize     │
│  MediaPipe      │
│  Hand Detector  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Open Camera    │
│  (640x480)      │
└────────┬────────┘
         │
         ▼
    ┌────────┐
    │  Loop  │◀──────────────────┐
    └───┬────┘                   │
        │                        │
        ▼                        │
┌─────────────────┐              │
│  Capture Frame  │              │
└────────┬────────┘              │
         │                       │
         ▼                       │
┌─────────────────┐              │
│  Flip & Convert │              │
│   BGR → RGB     │              │
└────────┬────────┘              │
         │                       │
         ▼                       │
┌─────────────────┐              │
│  Detect Hand    │              │
│  (MediaPipe)    │              │
└────────┬────────┘              │
         │                       │
    ┌────┴────┐                  │
    │ Found?  │                  │
    └────┬────┘                  │
      Yes│  No                   │
         │   │                   │
         │   └───────┐           │
         │           │           │
         ▼           ▼           │
┌─────────────┐  ┌────────────┐ │
│ Extract 21  │  │  Display   │ │
│ Landmarks   │  │ "Waiting"  │◀┘
└──────┬──────┘  └────────────┘
       │
       ▼
┌─────────────────┐
│ Count Fingers   │
│ (Tip vs Joint)  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Match Gesture   │
│ Rules           │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Display Result  │
│ + Landmarks     │
└────────┬────────┘
         │
         ▼
    ┌────────┐
    │ ESC?   │
    └───┬────┘
     No │  Yes
        │   │
        └───┤
            ▼
        ┌────────┐
        │  END   │
        └────────┘
```

## 3. Hand Landmark Structure

```
         8 (Index Tip)
         │
    7────│
    │    │
6───┘    │
│        │
5        12 (Middle Tip)
│        │
│   11───│
│   │    │
│   10   │
│   │    │     16 (Ring Tip)
│   9    │     │
│   │    │  15─┤
│   │    │  │  │
└───0────┴──┴──┴── Wrist
    │ 1  13    │
    │ │  │  14 │
    │ 2  │  │  │     20 (Pinky Tip)
    │ │  │  │  │     │
    │ 3  17─┴──┴──19─┤
    │ │     │     │  │
    4 │  18─┘     │  │
      │           │  │
   Thumb       Pinky │
    Tip              │
                    Rest

Landmark IDs:
0: Wrist
1-4: Thumb (4 = tip)
5-8: Index (8 = tip)
9-12: Middle (12 = tip)
13-16: Ring (16 = tip)
17-20: Pinky (20 = tip)
```

## 4. Gesture Recognition Logic

```
┌─────────────────────────────────────┐
│     FINGER STATE DETECTION          │
├─────────────────────────────────────┤
│                                     │
│  FOR each finger (Index-Pinky):    │
│    IF tip.y < pip.y:               │
│      finger_up = True              │
│    ELSE:                           │
│      finger_up = False             │
│                                     │
│  FOR Thumb:                        │
│    IF handedness == "Right":       │
│      IF tip.x > ip.x:              │
│        thumb_up = True             │
│    ELSE (Left hand):               │
│      IF tip.x < ip.x:              │
│        thumb_up = True             │
│                                     │
└─────────────────────────────────────┘
              │
              ▼
┌─────────────────────────────────────┐
│     GESTURE CLASSIFICATION          │
├─────────────────────────────────────┤
│                                     │
│  fingers_up = count(True values)   │
│                                     │
│  IF fingers_up == 5:               │
│    gesture = "STOP"                │
│                                     │
│  ELSE IF fingers_up == 0:          │
│    gesture = "NO"                  │
│                                     │
│  ELSE IF fingers_up == 1           │
│       AND index == True:           │
│    gesture = "YES"                 │
│                                     │
│  ELSE:                             │
│    gesture = "Unknown"             │
│                                     │
└─────────────────────────────────────┘
```

## 5. Class Structure

```
┌────────────────────────────────────────┐
│       HandGestureSystem                │
├────────────────────────────────────────┤
│  Attributes:                           │
│  • detector (HandLandmarker)          │
│  • gestures (dict)                    │
├────────────────────────────────────────┤
│  Methods:                              │
│                                        │
│  __init__(self)                       │
│  ├─ Initialize MediaPipe detector     │
│  └─ Configure detection parameters    │
│                                        │
│  count_fingers(landmarks, handedness) │
│  ├─ Analyze thumb position            │
│  ├─ Analyze other fingers             │
│  └─ Return [T,I,M,R,P] states        │
│                                        │
│  determine_gesture(fingers)           │
│  ├─ Count raised fingers              │
│  ├─ Match with rules                  │
│  └─ Return gesture name               │
│                                        │
│  run(self)                            │
│  ├─ Initialize camera                 │
│  ├─ WHILE camera open:                │
│  │   ├─ Capture frame                 │
│  │   ├─ Process frame                 │
│  │   ├─ Detect hands                  │
│  │   ├─ Recognize gesture             │
│  │   ├─ Draw UI                       │
│  │   └─ Check for ESC                 │
│  └─ Release resources                 │
│                                        │
└────────────────────────────────────────┘
```

## 6. UI Layout

```
┌─────────────────────────────────────────────┐
│ ╔═════════════════════════════════════════╗ │
│ ║    NexPlan Gesture System               ║ │
│ ╚═════════════════════════════════════════╝ │
│                                             │
│                                             │
│         ●  Hand                             │
│        /│\ Landmarks                        │
│       / │ \ (21 points)                     │
│         │                                   │
│        / \   Connected                      │
│       /   \  with lines                     │
│                                             │
│    Real-time camera feed                   │
│    with overlay visualization              │
│                                             │
│                                             │
│ ╔═════════════════════════════════════════╗ │
│ ║    Status: [GESTURE NAME]               ║ │
│ ╚═════════════════════════════════════════╝ │
└─────────────────────────────────────────────┘

Colors:
• Header: Purple (#3A1F5C)
• Landmarks: Green
• Connections: Red  
• Footer: Black
• Text: White
```

## 7. File Dependencies

```
main.py
  │
  ├─── requires ───▶ opencv-python
  │                  └─ Video I/O
  │
  ├─── requires ───▶ mediapipe
  │                  ├─ hand_landmarker.py
  │                  └─ hand_landmarker.task (model)
  │
  └─── requires ───▶ numpy
                     └─ Array operations

requirements.txt
  ├─ opencv-python
  ├─ mediapipe
  └─ numpy
```

## 8. Processing Timeline

```
Time →

Frame N:
│
├─ 0ms:    Capture frame
├─ 2ms:    Convert color space
├─ 8ms:    MediaPipe detection
├─ 10ms:   Landmark extraction
├─ 11ms:   Finger counting
├─ 12ms:   Gesture matching
├─ 15ms:   Draw UI elements
├─ 16ms:   Display frame
└─ 33ms:   Next frame (30 FPS)

Total: ~16ms per frame
FPS: ~60 (limited to monitor refresh)
```

## 9. Memory Layout

```
System Memory Distribution:

┌─────────────────────────────────┐
│  Python Runtime       │ 50 MB   │
├─────────────────────────────────┤
│  OpenCV Libraries     │ 100 MB  │
├─────────────────────────────────┤
│  MediaPipe Runtime    │ 150 MB  │
├─────────────────────────────────┤
│  Model (loaded)       │ 8 MB    │
├─────────────────────────────────┤
│  Video Buffer         │ 10 MB   │
├─────────────────────────────────┤
│  Application Code     │ 5 MB    │
├─────────────────────────────────┤
│  Other                │ 177 MB  │
└─────────────────────────────────┘
Total: ~500 MB
```

## 10. Deployment Architecture

```
Development:
┌─────────────────┐
│  Local Machine  │
│  • Python 3.12  │
│  • Virtual Env  │
│  • Webcam       │
└─────────────────┘

Future Deployment Options:

Web App:              Mobile App:           Desktop App:
┌──────────┐         ┌──────────┐          ┌──────────┐
│ Browser  │         │  Phone   │          │   PC     │
│ Streamlit│         │  Kivy    │          │ PyInstall│
│ Flask    │         │  Camera  │          │  .exe    │
└──────────┘         └──────────┘          └──────────┘
```

---

These diagrams represent the complete system architecture, data flow, 
and processing logic of the Hand Gesture to Text Conversion System.
