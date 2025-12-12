import cv2
import pygame
pygame.mixer.init()

eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_eye.xml")

cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("Could not open camera")
    raise SystemExit(1)

while True:
    ret, frame = cap.read()
    if not ret:
        print("Failed to read frame")
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    
    eyes = eye_cascade.detectMultiScale(gray, 1.1, 7)
    

    if len(eyes) > 0:
        
        for (x, y, w, h) in eyes:
            cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
        cv2.putText(frame, "Eyes is open", (20, 30),
                    cv2.FONT_HERSHEY_COMPLEX, 0.7, (0,255,0), 2)
        pygame.mixer.music.load("ss2.mp3")
        pygame.mixer.music.play()
    else:
        
          cv2.putText(frame, "Sutis ki kya ho mula?", (20, 30),
                    cv2.FONT_HERSHEY_COMPLEX, 0.7, (0,0,255), 2)
          
    
    cv2.imshow("Eye Detection Alert", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
