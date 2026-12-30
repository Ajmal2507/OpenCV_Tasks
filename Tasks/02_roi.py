import cv2

img = cv2.imread("D:/CV_Tasks/Images/roi_scene.png")
if img is None:
    raise FileNotFoundError("D:/CV_Tasks/Images/roi_scene.png")

# ROI format: image[y_start:y_end, x_start:x_end]
x, y, w, h = 205, 205, 405, 245
roi = img[y:y+h, x:x+w]

# Draw the ROI rectangle on a copy of the original
preview = img.copy()
cv2.rectangle(preview, (x, y), (x+w, y+h), (200, 0, 0), 4)

# new roi box
box2 = img.copy()
a, b = 650,340
ww = 250
hh = 150
# displaying the new roi box part alone
i = img.copy()
box2roi = i[b:b+hh, a:a+ww]

cv2.rectangle(box2, (a,b), (a+ww, b+hh), (0,255,0),3)


cv2.imshow("Original with ROI", preview)
cv2.imshow("Cropped ROI", roi)
cv2.imshow("greenbox",box2)
cv2.imshow("Box2 roi",box2roi)
# saved
newimg = "D:/CV_Tasks/Images/Save_cropedimage.png"
cv2.imwrite(newimg,roi)

adjusted_green_box = "D:/CV_Tasks/Images/Saved_greenbox_img.png"
cv2.imwrite(adjusted_green_box,box2)


cv2.waitKey(0)
cv2.destroyAllWindows()
