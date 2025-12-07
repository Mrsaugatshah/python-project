import cv2
img=cv2.imread("cat.jpg",cv2.IMREAD_GRAYSCALE)
edges=cv2.Canny(img,50,150)
ret,thresh_img=cv2.threshold(img,120,255,cv2.THRESH_BINARY)
cv2.imshow("canny_img",img)
cv2.imshow("thresholded_img",thresh_img)
cv2.waitKey(0)
cv2.destroyAllWindows()
