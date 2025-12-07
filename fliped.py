import cv2
image=cv2.imread("cat.jpg")
if image is None:
    print("image couldnot load")
else:
    flipped_horizental=cv2.flip(image,1)
    flipped_vertical=cv2.flip(image,0)
    flipped_both=cv2.flip(image,-1)
    cv2.imshow("flipped",flipped_horizental)
    cv2.imshow("flipped",flipped_vertical)
    cv2.imshow("flipped",flipped_both)





    cv2.waitKey(0)
    cv2.destroyAllWindows()
    
    


    