import numpy as np
import cv2

f_img = cv2.imread("/Users/jinheppell/Desktop/Coding/open cv/images/forest_landscape.jpg")
f_img_resized = cv2.resize(f_img,(800,600))

cv2.imshow("Final Result",f_img_resized)
cv2.waitKey(0)
cv2.destroyAllWindows()