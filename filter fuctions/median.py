import cv2

image = cv2.imread("cat.jpg")
if image is None:
    print("Could not load image: 'cat.jpg'")
else:
    blurred = cv2.medianBlur(image, 5)
    cv2.imshow("blur_img", blurred)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

