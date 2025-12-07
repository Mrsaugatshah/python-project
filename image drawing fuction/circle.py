import cv2
image=cv2.imread("cat.jpg")
if image is None:
    print("couldnot find image")
else:
    print("image load sucessfully")
    radius=50
    center=(410,200)
    color=(0,0,250)
    thickness=1
    cv2.circle(image,center,radius,color)
    cv2.imshow("circle_img",image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
