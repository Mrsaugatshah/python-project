import cv2
import os

# Use OpenCV bundled cascade files to avoid path issues
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_eye.xml")
smile_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_smile.xml")

if face_cascade.empty() or eye_cascade.empty() or smile_cascade.empty():
   print("Failed to load one or more cascade classifiers. Ensure OpenCV is installed correctly.")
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

   faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=7)

   for (x, y, w, h) in faces:
      cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

      roi_gray = gray[y : y + h, x : x + w]
      roi_color = frame[y : y + h, x : x + w]

      # detect eyes inside face region
      eyes = eye_cascade.detectMultiScale(roi_gray, scaleFactor=1.1, minNeighbors=6)
      if len(eyes) > 0:
         cv2.putText(frame, "Eyes detected", (x, y - 30), cv2.FONT_HERSHEY_COMPLEX, 0.6, (0, 255, 0), 2)
      else:
         cv2.putText(frame, "Eyes not detected", (x, y - 10), cv2.FONT_HERSHEY_COMPLEX, 0.6, (0, 0, 255), 2)

      # detect smile inside face region (parameters tuned to reduce false positives)
      smiles = smile_cascade.detectMultiScale(roi_gray, scaleFactor=1.7, minNeighbors=31)
      if len(smiles) > 0:
         cv2.putText(frame, "you are smiling", (x, y - 10), cv2.FONT_HERSHEY_COMPLEX, 0.6, (0, 255, 0), 2)
      else:   
         cv2.putText(frame, "you arenot smiling", (x, y - 10), cv2.FONT_HERSHEY_COMPLEX, 0.6, (0, 0, 255), 2)

   cv2.imshow("smart face detection", frame)

   if cv2.waitKey(1) & 0xFF == ord("q"):
      break

cap.release()
cv2.destroyAllWindows()


