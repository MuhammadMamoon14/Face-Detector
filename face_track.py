




import cv2
import os
import datetime

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------
CAPTURE_DIR = "captures"
CAMERA_INDEX = 0            # change if you have multiple cameras (0, 1, 2 ...)
RECT_COLOR = (0, 255, 0)    # green box around the face (B, G, R)
RECT_THICKNESS = 2
WINDOW_NAME = "Face Detector - by Syed Muhammad Saad Hasham"




def load_face_cascade():
    """Load OpenCV's pretrained Haar Cascade classifier for frontal faces."""
    cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    face_cascade = cv2.CascadeClassifier(cascade_path)
    if face_cascade.empty():
        raise IOError("Could not load Haar Cascade file. Check your OpenCV installation.")
    return face_cascade




def ensure_capture_dir():
    """Create the folder where captured images will be stored."""
    if not os.path.exists(CAPTURE_DIR):
        os.makedirs(CAPTURE_DIR)




def save_capture(frame):
    """Save the current frame with a timestamped filename."""
    ensure_capture_dir()
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = os.path.join(CAPTURE_DIR, f"capture_{timestamp}.jpg")
    cv2.imwrite(filename, frame)
    print(f"[INFO] Image saved: {filename}")
    return filename




def main():
    face_cascade = load_face_cascade()

    cap = cv2.VideoCapture(CAMERA_INDEX)
    if not cap.isOpened():
        print("[ERROR] Could not access the camera. "
              "Make sure it's connected and not used by another app.")
        return

    print("[INFO] Face Detector started.")
    print("[INFO] Press 'c' or SPACE to capture an image.")
    print("[INFO] Press 'q' or ESC to quit.")



    while True:
        ret, frame = cap.read()
        if not ret:
            print("[ERROR] Failed to grab frame from camera.")
            break

        # Convert to grayscale for faster, more accurate detection
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        # Detect faces
        faces = face_cascade.detectMultiScale(
            gray,
            scaleFactor=1.1,
            minNeighbors=5,
            minSize=(60, 60),
        )



        # Draw a rectangle (square-ish box) around each detected face
        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x + w, y + h), RECT_COLOR, RECT_THICKNESS)
            cv2.putText(
                frame, "Face", (x, y - 10),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, RECT_COLOR, 2
            )

        # Overlay instructions and face count on the video feed
        info_text = f"Faces detected: {len(faces)}  |  [C] Capture  [Q] Quit"
        cv2.putText(
            frame, info_text, (10, 25),
            cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2
        )



        cv2.imshow(WINDOW_NAME, frame)

        key = cv2.waitKey(1) & 0xFF

        if key in (ord('c'), ord('C'), 32):   # 'c' or SPACE
            save_capture(frame)

        elif key in (ord('q'), ord('Q'), 27):  # 'q' or ESC
            print("[INFO] Exiting Face Detector. Goodbye!")
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
