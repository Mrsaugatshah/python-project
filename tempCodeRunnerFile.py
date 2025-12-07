import cv2

image = cv2.imread("cat_gray.jpg")
if image is None:
    print("could not find the file: 'cat_gray.jpg'")
else:
    (h, w) = image.shape[:2]
    center = (w // 2, h // 2)
    M = cv2.getRotationMatrix2D(center, 90, 1.0)
    rotated = cv2.warpAffine(image, M, (w, h))

    cv2.imshow("original", image)
    cv2.imshow("rotated 90 degree", rotated)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    saved = cv2.imwrite("cat_rotated_90.jpg", rotated)
    if saved:
        print("Rotated image saved to 'cat_rotated_90.jpg'")
    else:
        print("Failed to save rotated image to 'cat_rotated_90.jpg'")