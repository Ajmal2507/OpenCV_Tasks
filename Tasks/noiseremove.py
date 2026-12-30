import cv2

image = cv2.imread("D:/CV_Tasks/Images/Blur_image.png")


resize = cv2.resize(image,(620,480))

cv2.imshow("Original iamge",resize)
# blur = cv2.GaussianBlur(resize,(9,9),0)
# cv2.imshow("Blured image", blur)
# nblur = cv2.blur(resize,(6,6))
# cv2.imshow("normal blur",nblur)
# can = cv2.Canny(blur,60,150)
# cv2.imshow("Canny blur",can)
# cv2.waitKey(0)