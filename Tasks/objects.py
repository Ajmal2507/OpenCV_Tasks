import cv2

image = cv2.imread("D:/CV_Tasks/Images/sample_objects.png")

# resize = cv2.resize(image,(620,480))
# gray = cv2.cvtColor(resize, cv2.COLOR_BGR2GRAY)
# blur = cv2.GaussianBlur(resize, (9,9), 0)
# cv2.imshow("Original image resized", resize)
# cv2.imshow("Gray image",gray)
# cv2.imshow("Gaussian Blur image", blur)
# cv2.waitKey(0)

if image is None:
    raise FileNotFoundError("Check images/sample_objects.png")
img = cv2.resize(image,(620,480))

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
blur = cv2.GaussianBlur(img, (5, 5), 0)
edges = cv2.Canny(gray, 60, 150)


cv2.imshow("Original", img)
cv2.imshow("Grayscale", gray)
cv2.imshow("Gaussian blur", blur)
cv2.imshow("Edges", edges)
cv2.waitKey(0)
cv2.destroyAllWindows()