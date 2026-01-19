import streamlit as st
import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
import numpy as np
import math
from PIL import Image
import pyttsx3
import threading
import queue

# Page Config
st.set_page_config(
    page_title="Sign Language Translator Pro",
    page_icon="🤟",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Text to Speech Setup
class TextToSpeech:
    def __init__(self):
        self.engine = pyttsx3.init()
        self.q = queue.Queue()
        self.worker_thread = threading.Thread(target=self.worker, daemon=True)
        self.worker_thread.start()

    def worker(self):
        while True:
            text = self.q.get()
            if text is None: break
            self.engine.say(text)
            self.engine.runAndWait()
            self.q.task_done()

    def speak(self, text):
        self.q.put(text)

# Initialize TTS in session state
if 'tts' not in st.session_state:
    st.session_state.tts = TextToSpeech()

# Custom CSS for Premium Look
st.markdown("""
    <style>
    /* Global Theme */
    .stApp {
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
        color: white;
    }
    
    /* Header */
    h1 {
        color: #00ff88;
        text-align: center;
        font-family: 'Segoe UI', sans-serif;
        text-shadow: 0 0 20px rgba(0, 255, 136, 0.5);
        margin-bottom: 0px;
    }
    
    .subtitle {
        text-align: center;
        color: #a0a0a0;
        margin-bottom: 30px;
        font-size: 1.2em;
    }
    
    /* Main Content Area */
    .main-container {
        display: flex;
        justify-content: center;
        gap: 20px;
    }
    
    /* Gesture Status Box */
    .gesture-box-container {
        display: flex;
        justify-content: center;
        margin-top: 20px;
    }
    
    .gesture-box {
        background: rgba(0, 0, 0, 0.6);
        border: 2px solid #00ff88;
        border-radius: 15px;
        padding: 30px 60px;
        text-align: center;
        box-shadow: 0 0 30px rgba(0, 255, 136, 0.3);
        backdrop-filter: blur(10px);
        animation: pulse 2s infinite;
        min-width: 400px;
    }
    
    .gesture-name {
        font-size: 4em;
        font-weight: 800;
        color: #00ff88;
        margin: 0;
        line-height: 1.2;
    }
    
    .gesture-meaning {
        color: #ddd;
        font-size: 1.5em;
        margin-top: 10px;
    }
    
    @keyframes pulse {
        0% { box-shadow: 0 0 30px rgba(0, 255, 136, 0.3); }
        50% { box-shadow: 0 0 50px rgba(0, 255, 136, 0.6); }
        100% { box-shadow: 0 0 30px rgba(0, 255, 136, 0.3); }
    }
    
    /* Sidebar Styling */
    section[data-testid="stSidebar"] {
        background-color: #0f172a;
        border-right: 1px solid #1e293b;
    }
    
    .sidebar-header {
        color: #00ff88;
        font-size: 1.5em;
        margin-bottom: 20px;
        border-bottom: 2px solid #00ff88;
        padding-bottom: 10px;
    }
    
    .gesture-item {
        background: #1e293b;
        padding: 15px;
        margin-bottom: 10px;
        border-radius: 8px;
        border-left: 4px solid #3b82f6;
        transition: transform 0.2s;
    }
    
    .gesture-item:hover {
        transform: translateX(5px);
        background: #334155;
    }
    
    .gesture-item-title {
        color: white;
        font-weight: bold;
        font-size: 1.1em;
    }
    
    .gesture-item-desc {
        color: #94a3b8;
        font-size: 0.9em;
    }
    </style>
""", unsafe_allow_html=True)

class GestureRecognizer:
    def __init__(self):
        try:
            base_options = python.BaseOptions(model_asset_path='hand_landmarker.task')
            options = vision.HandLandmarkerOptions(
                base_options=base_options,
                num_hands=1,
                min_hand_detection_confidence=0.5,
                min_hand_presence_confidence=0.5,
                min_tracking_confidence=0.5)
            self.detector = vision.HandLandmarker.create_from_options(options)
        except Exception as e:
            st.error(f"Error initializing model: {e}")

        self.gesture_meanings = {
            "HELLO": "👋 Hi / Greetings",
            "THANK YOU": "🙏 Thanks / Gratitude",
            "HELP": "🆘 Need Assistance",
            "PLEASE": "🙏 Request",
            "YES": "✅ Affirmative / Agree",
            "NO": "❌ Negative / Disagree",
            "OK": "👌 All Good",
            "I LOVE YOU": "❤️ Affection",
        }

    def calculate_distance(self, point1, point2):
        return math.sqrt((point1.x - point2.x)**2 + (point1.y - point2.y)**2)

    def is_finger_extended(self, landmarks, finger_tip_idx, finger_pip_idx):
        return landmarks[finger_tip_idx].y < landmarks[finger_pip_idx].y

    def is_thumb_extended(self, landmarks, handedness_label):
        thumb_tip = landmarks[4]
        thumb_ip = landmarks[3]
        if handedness_label == 'Right':
            return thumb_tip.x > thumb_ip.x
        else:
            return thumb_tip.x < thumb_ip.x

    def recognize_gesture(self, landmarks, handedness_label):
        thumb_extended = self.is_thumb_extended(landmarks, handedness_label)
        index_extended = self.is_finger_extended(landmarks, 8, 6)
        middle_extended = self.is_finger_extended(landmarks, 12, 10)
        ring_extended = self.is_finger_extended(landmarks, 16, 14)
        pinky_extended = self.is_finger_extended(landmarks, 20, 18)
        
        fingers_up = sum([thumb_extended, index_extended, middle_extended, ring_extended, pinky_extended])
        
        if fingers_up == 5: return "HELLO"
        if not thumb_extended and index_extended and middle_extended and ring_extended and pinky_extended: return "THANK YOU"
        if thumb_extended and fingers_up >= 4: return "PLEASE"
        if fingers_up == 0: return "YES"
        if not thumb_extended and index_extended and middle_extended and not ring_extended and not pinky_extended: return "NO"
        
        # OK Gesture
        thumb_tip = landmarks[4]
        index_tip = landmarks[8]
        circle_distance = self.calculate_distance(thumb_tip, index_tip)
        if circle_distance < 0.05 and middle_extended and ring_extended: return "OK"
        
        if thumb_extended and index_extended and not middle_extended and not ring_extended and pinky_extended: return "I LOVE YOU"
        if thumb_extended and index_extended and middle_extended and ring_extended and not pinky_extended: return "HELP"
        
        return None

    def process_frame(self, frame):
        image_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=image_rgb)
        detection_result = self.detector.detect(mp_image)
        
        gesture_name = None
        
        if detection_result.hand_landmarks:
            for idx, hand_landmarks in enumerate(detection_result.hand_landmarks):
                h, w = frame.shape[:2]
                
                # Draw connections first (thicker)
                connections = [
                    (0, 1), (1, 2), (2, 3), (3, 4),
                    (0, 5), (5, 6), (6, 7), (7, 8),
                    (0, 9), (9, 10), (10, 11), (11, 12),
                    (0, 13), (13, 14), (14, 15), (15, 16),
                    (0, 17), (17, 18), (18, 19), (19, 20),
                    (5, 9), (9, 13), (13, 17)
                ]
                for start_idx, end_idx in connections:
                    start = hand_landmarks[start_idx]
                    end = hand_landmarks[end_idx]
                    cv2.line(frame, 
                            (int(start.x * w), int(start.y * h)), 
                            (int(end.x * w), int(end.y * h)), 
                            (0, 255, 0), 4) # Green lines

                # Draw landmarks (dots)
                for landmark in hand_landmarks:
                    x = int(landmark.x * w)
                    y = int(landmark.y * h)
                    cv2.circle(frame, (x, y), 6, (0, 0, 255), -1) # Red dots
                    
                handedness_label = detection_result.handedness[idx][0].category_name
                gesture_name = self.recognize_gesture(hand_landmarks, handedness_label)
        
        return frame, gesture_name

# Main Layout
st.markdown("<h1>🤟 Sign Language Translator Pro</h1>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>AI-Powered Communication | Real-time Detection | Voice Output</div>", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown("<div class='sidebar-header'>📖 Gesture Guide</div>", unsafe_allow_html=True)
    
    gestures = [
        ("👋 HELLO", "Open palm, 5 fingers up"),
        ("🙏 THANK YOU", "4 fingers up, thumb down"),
        ("✅ YES", "Closed fist"),
        ("❌ NO", "Peace sign (index + middle)"),
        ("👌 OK", "Thumb & index circle"),
        ("❤️ I LOVE YOU", "Thumb + index + pinky"),
        ("🆘 HELP", "4 fingers (no pinky)"),
        ("🙏 PLEASE", "Open hand with thumb")
    ]
    
    for title, desc in gestures:
        st.markdown(f"""
        <div class="gesture-item">
            <div class="gesture-item-title">{title}</div>
            <div class="gesture-item-desc">{desc}</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    voice_enabled = st.checkbox("🔊 Enable Voice Output", value=True)

# Main Camera Section
col1, col2 = st.columns([2, 1])

# State for last gesture to avoid repetitive speech
if 'last_gesture' not in st.session_state:
    st.session_state.last_gesture = None

with col1:
    st.markdown("### 📷 Live Feed")
    run = st.checkbox('Start Camera', value=False)
    FRAME_WINDOW = st.image([])

with col2:
    st.markdown("### 🎯 Detection Status")
    gesture_placeholder = st.empty()

if run:
    recognizer = GestureRecognizer()
    camera = cv2.VideoCapture(0)
    
    while run:
        ret, frame = camera.read()
        if not ret:
            st.error("Camera error. Please ensure camera is connected.")
            break
            
        frame = cv2.flip(frame, 1)
        processed_frame, gesture = recognizer.process_frame(frame)
        
        # Update video feed
        FRAME_WINDOW.image(processed_frame, channels="BGR", use_container_width=True)
        
        # Update gesture status
        if gesture and gesture in recognizer.gesture_meanings:
            gesture_placeholder.markdown(f"""
                <div class="gesture-box-container">
                    <div class="gesture-box">
                        <div class="gesture-name">{gesture}</div>
                        <div class="gesture-meaning">{recognizer.gesture_meanings[gesture]}</div>
                    </div>
                </div>
            """, unsafe_allow_html=True)
            
            # Text to Speech
            if voice_enabled and gesture != st.session_state.last_gesture:
                st.session_state.tts.speak(gesture.lower())
                st.session_state.last_gesture = gesture
        else:
            gesture_placeholder.markdown("""
                <div class="gesture-box-container">
                    <div class="gesture-box" style="border-color: #666; animation: none;">
                        <div class="gesture-name" style="color: #666;">Waiting...</div>
                        <div class="gesture-meaning">Show a gesture</div>
                    </div>
                </div>
            """, unsafe_allow_html=True)
            st.session_state.last_gesture = None
            
    camera.release()
else:
    FRAME_WINDOW.image(np.zeros((480, 640, 3), dtype=np.uint8), caption="Camera Off", channels="BGR")
    gesture_placeholder.markdown("""
        <div class="gesture-box-container">
            <div class="gesture-box" style="border-color: #666; animation: none;">
                <div class="gesture-name" style="color: #666;">Ready</div>
                <div class="gesture-meaning">Click 'Start Camera'</div>
            </div>
        </div>
    """, unsafe_allow_html=True)
