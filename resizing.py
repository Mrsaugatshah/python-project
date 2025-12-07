import cv2
image=cv2.imread("cat.jpg")
if image is None:
    print("Failed to load image.")
else:
    print("Image loaded successfully.")
    resized_image=cv2.resize(image,(300,300))
    cv2.imshow("Resized Image",resized_image)
    cv2.imwrite("cat_resized.jpg",resized_image)
    cv2.waitKey(0)  
    cv2.destroyAllWindows()
