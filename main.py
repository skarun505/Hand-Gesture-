import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
import numpy as np
import math

class HandGestureSystem:
    def __init__(self):
        # Create HandLandmarker options
        base_options = python.BaseOptions(model_asset_path='hand_landmarker.task')
        options = vision.HandLandmarkerOptions(
            base_options=base_options,
            num_hands=1,
            min_hand_detection_confidence=0.5,
            min_hand_presence_confidence=0.5,
            min_tracking_confidence=0.5)
        
        self.detector = vision.HandLandmarker.create_from_options(options)
        
        # Sign Language Gestures Mapping
        self.gesture_meanings = {
            "HELLO": "Hi / Greetings",
            "THANK YOU": "Thanks / Gratitude",
            "HELP": "Need Assistance",
            "PLEASE": "Request",
            "YES": "Affirmative / Agree",
            "NO": "Negative / Disagree",
            "OK": "All Good",
            "I LOVE YOU": "Affection",
            "STOP": "Wait / Stop"
        }
        
        self.current_gesture = "Waiting..."
        self.gesture_text = ""

    def calculate_distance(self, point1, point2):
        """Calculate Euclidean distance between two points"""
        return math.sqrt((point1.x - point2.x)**2 + (point1.y - point2.y)**2)

    def is_finger_extended(self, landmarks, finger_tip_idx, finger_pip_idx):
        """Check if a finger is extended based on tip and pip positions"""
        return landmarks[finger_tip_idx].y < landmarks[finger_pip_idx].y

    def is_thumb_extended(self, landmarks, handedness_label):
        """Check if thumb is extended"""
        thumb_tip = landmarks[4]
        thumb_ip = landmarks[3]
        
        if handedness_label == 'Right':
            return thumb_tip.x > thumb_ip.x
        else:
            return thumb_tip.x < thumb_ip.x

    def recognize_gesture(self, landmarks, handedness_label):
        """Recognize sign language gestures"""
        
        # Get finger states
        thumb_extended = self.is_thumb_extended(landmarks, handedness_label)
        index_extended = self.is_finger_extended(landmarks, 8, 6)
        middle_extended = self.is_finger_extended(landmarks, 12, 10)
        ring_extended = self.is_finger_extended(landmarks, 16, 14)
        pinky_extended = self.is_finger_extended(landmarks, 20, 18)
        
        # Count extended fingers
        fingers_up = sum([thumb_extended, index_extended, middle_extended, ring_extended, pinky_extended])
        
        # HELLO - Open palm waving (all fingers up)
        if fingers_up == 5:
            return "HELLO"
        
        # THANK YOU - Hand near chin/mouth (fingers together, thumb out)
        # Simplified: Flat hand with all fingers except thumb
        if not thumb_extended and index_extended and middle_extended and ring_extended and pinky_extended:
            return "THANK YOU"
        
        # PLEASE - Circular motion on chest (palm flat)
        # Simplified: Open hand palm forward
        if thumb_extended and fingers_up >= 4:
            return "PLEASE"
        
        # YES - Fist nodding (closed fist)
        if fingers_up == 0:
            return "YES"
        
        # NO - Index and middle fingers extended together (like scissors)
        if not thumb_extended and index_extended and middle_extended and not ring_extended and not pinky_extended:
            return "NO"
        
        # OK - Thumb and index forming circle
        thumb_tip = landmarks[4]
        index_tip = landmarks[8]
        circle_distance = self.calculate_distance(thumb_tip, index_tip)
        
        if circle_distance < 0.05 and middle_extended and ring_extended:
            return "OK"
        
        # I LOVE YOU - Thumb, index, and pinky extended
        if thumb_extended and index_extended and not middle_extended and not ring_extended and pinky_extended:
            return "I LOVE YOU"
        
        # HELP / STOP - Specific gesture with 3-4 fingers
        if thumb_extended and index_extended and middle_extended and ring_extended and not pinky_extended:
            return "HELP"
        
        # STOP - Palm facing forward (all 5 fingers)
        if fingers_up == 5 and landmarks[0].y > landmarks[9].y:
            return "STOP"
        
        return "Unknown"

    def run(self):
        cap = cv2.VideoCapture(0)
        
        font = cv2.FONT_HERSHEY_SIMPLEX
        
        # Instructions
        print("\n" + "="*60)
        print("SIGN LANGUAGE GESTURE RECOGNITION")
        print("="*60)
        print("\nRecognizable Gestures:")
        print("1. HELLO - Open palm, all fingers up")
        print("2. THANK YOU - Flat hand (4 fingers, no thumb)")
        print("3. YES - Closed fist")
        print("4. NO - Index & middle fingers up (peace sign)")
        print("5. OK - Thumb & index touching, other fingers up")
        print("6. I LOVE YOU - Thumb, index, pinky up")
        print("7. HELP - Four fingers up (no pinky)")
        print("8. PLEASE - Open hand with thumb")
        print("\nPress ESC to exit\n")
        print("="*60)
        
        while cap.isOpened():
            success, image = cap.read()
            if not success:
                print("Ignoring empty camera frame.")
                continue

            # Flip the image horizontally for selfie-view
            image = cv2.flip(image, 1)
            
            # Convert BGR to RGB
            image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
            
            # Create MediaPipe Image
            mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=image_rgb)
            
            # Process
            detection_result = self.detector.detect(mp_image)
            
            # Draw
            h, w, c = image.shape
            
            # Header Bar
            cv2.rectangle(image, (0, 0), (w, 100), (58, 31, 92), -1)  # Dark Purple
            cv2.putText(image, "Sign Language Translator", (20, 40), font, 1.2, (255, 255, 255), 2, cv2.LINE_AA)
            cv2.putText(image, "For Deaf & Mute Communication", (20, 75), font, 0.6, (200, 200, 200), 1, cv2.LINE_AA)
            
            gesture_name = "Waiting for gesture..."
            gesture_meaning = ""
            
            if detection_result.hand_landmarks:
                for idx, hand_landmarks in enumerate(detection_result.hand_landmarks):
                    # Draw landmarks
                    for landmark in hand_landmarks:
                        x = int(landmark.x * w)
                        y = int(landmark.y * h)
                        cv2.circle(image, (x, y), 5, (0, 255, 0), -1)
                    
                    # Draw connections
                    connections = [
                        (0, 1), (1, 2), (2, 3), (3, 4),  # Thumb
                        (0, 5), (5, 6), (6, 7), (7, 8),  # Index
                        (0, 9), (9, 10), (10, 11), (11, 12),  # Middle
                        (0, 13), (13, 14), (14, 15), (15, 16),  # Ring
                        (0, 17), (17, 18), (18, 19), (19, 20),  # Pinky
                        (5, 9), (9, 13), (13, 17)  # Palm
                    ]
                    
                    for connection in connections:
                        start_idx, end_idx = connection
                        start = hand_landmarks[start_idx]
                        end = hand_landmarks[end_idx]
                        start_point = (int(start.x * w), int(start.y * h))
                        end_point = (int(end.x * w), int(end.y * h))
                        cv2.line(image, start_point, end_point, (255, 0, 0), 3)
                    
                    # Determine handedness
                    handedness_label = detection_result.handedness[idx][0].category_name
                    
                    # Recognize gesture
                    gesture_name = self.recognize_gesture(hand_landmarks, handedness_label)
                    
                    if gesture_name in self.gesture_meanings:
                        gesture_meaning = self.gesture_meanings[gesture_name]
            
            # Display Detected Gesture - Main Display (Center)
            if gesture_name != "Waiting for gesture..." and gesture_name != "Unknown":
                # Large gesture name in center
                text_size = cv2.getTextSize(gesture_name, font, 2, 3)[0]
                text_x = (w - text_size[0]) // 2
                text_y = h // 2
                
                # Background for text
                cv2.rectangle(image, (text_x - 20, text_y - 60), 
                             (text_x + text_size[0] + 20, text_y + 20), 
                             (0, 0, 0), -1)
                cv2.rectangle(image, (text_x - 20, text_y - 60), 
                             (text_x + text_size[0] + 20, text_y + 20), 
                             (0, 255, 0), 3)
                
                cv2.putText(image, gesture_name, (text_x, text_y), font, 2, (0, 255, 255), 3, cv2.LINE_AA)
                
                # Meaning below
                if gesture_meaning:
                    meaning_size = cv2.getTextSize(gesture_meaning, font, 1, 2)[0]
                    meaning_x = (w - meaning_size[0]) // 2
                    cv2.putText(image, f"({gesture_meaning})", (meaning_x, text_y + 50), 
                               font, 1, (255, 255, 255), 2, cv2.LINE_AA)
            
            # Footer Status Bar
            cv2.rectangle(image, (0, h-80), (w, h), (30, 30, 30), -1)
            status_text = f"Gesture: {gesture_name}"
            cv2.putText(image, status_text, (20, h-45), font, 0.8, (255, 255, 255), 2)
            cv2.putText(image, "Press ESC to exit", (20, h-15), font, 0.5, (150, 150, 150), 1)

            cv2.imshow('Sign Language Gesture Recognition', image)
            
            if cv2.waitKey(5) & 0xFF == 27:  # Esc to exit
                break
                
        cap.release()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    system = HandGestureSystem()
    system.run()
