import cv2
image=cv2.imread("cat.jpg")
if image is None:
    print("couldnot find image")
else:
    print("image load sucessfully")
    pt1=(200,100)
    pt2=(200,100)
    color=(255,0,0)
    thickness=2
    cv2.line(image,pt1,pt2,color,thickness)
    cv2.imshow("line_img",image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
