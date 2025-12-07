import cv2

image = cv2.imread("cat.jpg")
if image is None:
    print("could not find image: 'cat.jpg'")
else:
    print("image loaded successfully")
    cv2.putText(
        image,
        "bila bilu hya python mya aya",
        (50, 300),
        cv2.FONT_HERSHEY_SIMPLEX,
        1.2,
        (0, 0, 255),
        2,
        cv2.LINE_AA,
    )
    cv2.imshow("text_img", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    