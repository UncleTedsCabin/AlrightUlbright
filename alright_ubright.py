import cv2
import mediapipe as mp
import subprocess
import time
import platform

# --- CONFIGURATION ---
SHUTDOWN_THRESHOLD = 5  # Seconds of absence before trigger
# ---------------------

mp_face = mp.solutions.face_detection.FaceDetection(model_selection=1, min_detection_confidence=0.5)
cap = cv2.VideoCapture(0)

print("Monitoring active. Close this window to stop.")

last_seen = time.time()

def trigger_shutdown():
    os_name = platform.system()
    if os_name == "Windows":
        subprocess.run(["shutdown", "/s", "/t", "0"])
    elif os_name == "Linux" or os_name == "Darwin": # Darwin is macOS
        subprocess.run(["sudo", "shutdown", "-h", "now"])

try:
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        results = mp_face.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))

        if results.detections:
            last_seen = time.time()
        else:
            if time.time() - last_seen > SHUTDOWN_THRESHOLD:
                print("User absent. Initiating shutdown.")
                trigger_shutdown()
                break
finally:
    cap.release()
    cv2.destroyAllWindows()
