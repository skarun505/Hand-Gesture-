"""
Test script to verify MediaPipe installation and basic functionality
Run this if you want to test the system without camera
"""

import sys

def test_imports():
    """Test if all required modules can be imported"""
    print("Testing imports...")
    
    try:
        import cv2
        print(f"✅ OpenCV installed: version {cv2.__version__}")
    except ImportError as e:
        print(f"❌ OpenCV import failed: {e}")
        return False
    
    try:
        import mediapipe as mp
        print(f"✅ MediaPipe installed: version {mp.__version__}")
    except ImportError as e:
        print(f"❌ MediaPipe import failed: {e}")
        return False
    
    try:
        from mediapipe.tasks import python
        from mediapipe.tasks.python import vision
        print("✅ MediaPipe tasks accessible")
    except ImportError as e:
        print(f"❌ MediaPipe tasks import failed: {e}")
        return False
    
    try:
        import numpy as np
        print(f"✅ NumPy installed: version {np.__version__}")
    except ImportError as e:
        print(f"❌ NumPy import failed: {e}")
        return False
    
    return True

def test_model_file():
    """Test if model file exists"""
    print("\nTesting model file...")
    import os
    
    model_path = "hand_landmarker.task"
    if os.path.exists(model_path):
        size_mb = os.path.getsize(model_path) / (1024 * 1024)
        print(f"✅ Model file found: {size_mb:.2f} MB")
        return True
    else:
        print(f"❌ Model file not found: {model_path}")
        return False

def test_camera():
    """Test if camera is accessible"""
    print("\nTesting camera access...")
    try:
        import cv2
        cap = cv2.VideoCapture(0)
        if cap.isOpened():
            ret, frame = cap.read()
            if ret:
                h, w = frame.shape[:2]
                print(f"✅ Camera accessible: {w}x{h} resolution")
                cap.release()
                return True
            else:
                print("❌ Camera opened but can't read frame")
                cap.release()
                return False
        else:
            print("❌ Cannot open camera (might be in use)")
            return False
    except Exception as e:
        print(f"❌ Camera test failed: {e}")
        return False

def main():
    print("=" * 50)
    print("Hand Gesture System - Environment Test")
    print("=" * 50)
    
    results = []
    
    # Run tests
    results.append(("Import Test", test_imports()))
    results.append(("Model File Test", test_model_file()))
    results.append(("Camera Test", test_camera()))
    
    # Summary
    print("\n" + "=" * 50)
    print("Test Summary")
    print("=" * 50)
    
    all_passed = True
    for test_name, passed in results:
        status = "✅ PASSED" if passed else "❌ FAILED"
        print(f"{test_name}: {status}")
        if not passed:
            all_passed = False
    
    print("=" * 50)
    if all_passed:
        print("✅ All tests passed! System is ready to run.")
        print("\nRun the main application with:")
        print("  python main.py")
    else:
        print("❌ Some tests failed. Please check the errors above.")
        print("\nTroubleshooting:")
        print("  1. Ensure virtual environment is activated")
        print("  2. Run: pip install -r requirements.txt")
        print("  3. Check camera is not used by another app")
    print("=" * 50)

if __name__ == "__main__":
    main()
