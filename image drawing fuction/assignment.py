import cv2

image = cv2.imread("cat.jpg")
if image is None:
    print("image could not be found")
else:
    print("image is successfully loaded")
    user = input("What do you want to draw? (line, rectangle, circle, text): ").strip().lower()

    if user == "line":
        color = (255, 0, 0)
        thickness = int(input("Enter the thickness: "))
        pt1_str = input("Enter pt1 (x,y): ")
        x1, y1 = pt1_str.split(",")
        pt1 = (int(x1), int(y1))
        pt2_str = input("Enter pt2 (x,y): ")
        x2, y2 = pt2_str.split(",")
        pt2 = (int(x2), int(y2))
        cv2.line(image, pt1, pt2, color, thickness)

    elif user == "rectangle":
        color = (0, 255, 0)
        thickness = int(input("Enter the thickness: "))
        pt1_str = input("Enter top-left (x,y): ")
        x1, y1 = pt1_str.split(",")
        pt1 = (int(x1), int(y1))
        pt2_str = input("Enter bottom-right (x,y): ")
        x2, y2 = pt2_str.split(",")
        pt2 = (int(x2), int(y2))
        cv2.rectangle(image, pt1, pt2, color, thickness)

    elif user == "circle":
        color = (0, 0, 255)
        thickness = int(input("Enter the thickness: "))
        center_str = input("Enter center (x,y): ")
        cx, cy = center_str.split(",")
        center = (int(cx), int(cy))
        radius = int(input("Enter radius: "))
        cv2.circle(image, center, radius, color, thickness)

    elif user == "text":
        color = (255, 255, 0)
        text = input("Enter text: ")
        pos_str = input("Enter position (x,y): ")
        px, py = pos_str.split(",")
        pos = (int(px), int(py))
        cv2.putText(image, text, pos, cv2.FONT_HERSHEY_SIMPLEX, 1.0, color, 2)

    else:
        print(f"Unknown option: '{user}'")
        image = None

    if image is not None:
        cv2.imshow("drawing_result", image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()



