import cv2
import numpy as np

image = cv2.imread("saugat.jpg")
if image is None:
   print("Could not load image: 'saugat.jpg'")
else:
   sharpen_kernel = np.array([
      [0, -1, 0],
      [-1, 5, -1],
      [0, -1, 0],
   ], dtype=np.float32)

   sharpened = cv2.filter2D(image, -1, sharpen_kernel)
   cv2.imshow("sharpened_img", sharpened)
   cv2.waitKey(0)
   cv2.destroyAllWindows()

   saved = cv2.imwrite("saugat_sharpened.jpg", sharpened)
   if saved:
      print("Saved 'saugat_sharpened.jpg'")
   else:
      print("Failed to save sharpened image")