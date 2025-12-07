import cv2

cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("Could not open camera")
    raise SystemExit(1)

frame_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
frame_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps = 20
codec = cv2.VideoWriter_fourcc(*"XVID")

while True:
    user_input = input("Read or Save? (r/s or q to quit): ").strip().lower()

    if user_input == "r":
        print("Live stream mode - press 'q' to stop, 's' to save recording")
        while True:
            ret, frame = cap.read()
            if not ret:
                print("Could not read frame")
                break

            cv2.imshow("frame", frame)
            key = cv2.waitKey(1) & 0xFF

            if key == ord("q"):
                print("Exiting live stream")
                break
            elif key == ord("s"):
                print("Starting to record...")
                break

    elif user_input == "s":
        recorder = cv2.VideoWriter("my_video.avi", codec, fps, (frame_width, frame_height))
        if not recorder.isOpened():
            print("Could not create video writer")
            break

        print("Recording... press 'q' in window or Ctrl+C to stop")
        while True:
            ret, frame = cap.read()
            if not ret:
                print("Could not read frame")
                break

            recorder.write(frame)
            cv2.imshow("recording", frame)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                print("Recording stopped")
                break

        recorder.release()
        print("Video saved to 'my_video.avi'")

    elif user_input == "q":
        print("Exiting...")
        break

    else:
        print("Invalid input. Please enter 'r', 's', or 'q'")

cap.release()
cv2.destroyAllWindows()    

