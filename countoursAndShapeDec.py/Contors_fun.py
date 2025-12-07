import cv2

img = cv2.imread("cat.jpg")
if img is None:
    print("Could not load image: 'cat.jpg'")
else:
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    _, thresh_img = cv2.threshold(gray, 180, 255, cv2.THRESH_BINARY)

    # find contours
    contours, hierarchy = cv2.findContours(thresh_img, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

    # to draw
    cv2.drawContours(img, contours, -1, (0, 202, 0), 3)

    # find approx and determine shape
    for contour in contours:
        approx = cv2.approxPolyDP(contour, 0.01 * cv2.arcLength(contour, True), True)
        corners = len(approx)

        if corners < 1:
            shape_name = "unknown"
        elif corners == 3:
            shape_name = "triangle"
        elif corners == 4:
            shape_name = "rectangle"
        elif corners == 5:
            shape_name = "pentagon"
        else:
            shape_name = "circle"

        cv2.drawContours(img, [approx], -1, (0, 202, 0), 3)
        x = approx.ravel()[0]
        y = approx.ravel()[1] - 10
        cv2.putText(img, shape_name, (x, y), cv2.FONT_HERSHEY_COMPLEX, 0.6, (255, 0, 0), 2)

    cv2.imshow("contours", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    saved = cv2.imwrite("cat_contours.jpg", img)
    if saved:
        print("Contours image saved to 'cat_contours.jpg'")
    else:
        print("Failed to save contours image")