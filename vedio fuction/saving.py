import cv2

camera = cv2.VideoCapture(0)
if not camera.isOpened():
    print("Could not open camera")
    raise SystemExit(1)

frame_width = int(camera.get(cv2.CAP_PROP_FRAME_WIDTH))
frame_height = int(camera.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps = 20

codec = cv2.VideoWriter_fourcc(*"XVID")
recorder = cv2.VideoWriter("my_video.avi", codec, fps, (frame_width, frame_height))

if not recorder.isOpened():
    print("Could not create video writer")
    camera.release()
    raise SystemExit(1)

while True:
    success, image = camera.read()

    if not success:
        print("Could not read frame")
        break

    recorder.write(image)
    cv2.imshow("recording live", image)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        print("Stopping recording...")
        break

recorder.release()
camera.release()
cv2.destroyAllWindows()
print("Video saved to 'my_video.avi'")
