import cv2
image=cv2.imread("cat.jpg")
if image is None:
    print("Failed to load image.")
else:
    cropped=image[100:400,100:400]
    cv2.imshow("origalal image", image)
    cv2.imshow("croped image",cropped)
    cv2.waitKey(0)
    cv2.destroyAllWindows()