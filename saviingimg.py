import cv2 
image=cv2.imread("ananta.jpg")
if image is not None:
    sucess=cv2.imwrite("ananta_copy.jpg", image)
    if sucess :
        print("Image saved successfully.")