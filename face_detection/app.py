import cv2
import os

base = os.path.dirname(__file__)
cascade_path = os.path.join(base, "haarcascade_frontalface_default.xml")

face_cascade = cv2.CascadeClassifier(cascade_path)
if face_cascade.empty():
  # Fallback: try OpenCV's bundled haarcascade path (handles Unicode/OneDrive path issues)
  bundled = os.path.join(cv2.data.haarcascades, "haarcascade_frontalface_default.xml")
  face_cascade = cv2.CascadeClassifier(bundled)
  if not face_cascade.empty():
    print(f"Loaded cascade from bundled OpenCV data: '{bundled}'")
  else:
    print(f"Failed to load cascade from '{cascade_path}' and fallback '{bundled}'")
    print("Options: 1) place 'haarcascade_frontalface_default.xml' in the same folder as this script,")
    print("         2) move the project to a path without non-ASCII characters, or")
    print("         3) install OpenCV's data or use the bundled cascade (see cv2.data.haarcascades)")
    raise SystemExit(1)

cap = cv2.VideoCapture(0)
if not cap.isOpened():
  print("Could not open camera")
  raise SystemExit(1)

while True:
  ret, frame = cap.read()
  if not ret:
    print("Failed to read frame from camera")
    break

  gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

  faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)
  # detectMultiScale scans image for faces; scaleFactor and minNeighbors control sensitivity
  for (x, y, w, h) in faces:
    cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 1)

  cv2.imshow("webcam_face_detect", frame)
  if cv2.waitKey(1) & 0xFF == ord('q'):
    break

cap.release()
cv2.destroyAllWindows()
