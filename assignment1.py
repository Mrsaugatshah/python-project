import cv2

file_name = input("enter image file name")
image=cv2.imread(file_name)
if image is None:
    print("Failed to load image.")
else:
   
    gray=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
con_sav=input("do you want to save or show the image (show/save)")
if con_sav=="save":
    con_sav=cv2.imwrite("image_copy.jpg", gray)
    if con_sav:
        print("image saved successfully")
elif con_sav=="show":
    con_sav=cv2.imshow("image_copy", gray)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
