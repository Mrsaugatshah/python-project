import cv2

image = cv2.imread("cat.jpg")
if image is None:
    print("Could not load image: 'cat.jpg'")
else:
    blurred = cv2.GaussianBlur(image, (7, 7), 3)
    cv2.imshow("blur_img", blurred)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    saved = cv2.imwrite("cat_blurred.jpg", blurred)
    if saved:
        print("Blurred image saved to 'cat_blurred.jpg'")
    else:
        print("Failed to save blurred image")