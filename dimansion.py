import cv2 
image=cv2.imread("ananta.jpg")
if image is not None:
    h,w,c=image.shape
    print(f"Height: {h}, Width: {w}, Channels: {c}")
else:
    print("Failed to load image.")
    