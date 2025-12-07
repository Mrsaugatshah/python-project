import cv2
image=cv2.imread("cat.jpg")
if image is None:
    print("couldnot find image")
else:
    print("image load sucessfully")
    pt1=(350,50)
    pt2=(550,210)
    color=(0,0,250)
    thickness=1
    cv2.rectangle(image,pt1,pt2,color,thickness)
    cv2.imshow("rectage_img",image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()