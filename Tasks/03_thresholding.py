import cv2

image = cv2.imread("D:/CV_Tasks/Images/Blur_image.png")
if image is None:
    raise FileNotFoundError("D:/CV_Tasks/Images/Blur_image.png")

img = cv2.resize(image,(620,480))
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Binary threshold: pixels above 120 become white; others become black
_, binary = cv2.threshold(gray, 50, 255, cv2.THRESH_BINARY)

# Otsu automatically selects a threshold value
otsu_value, otsu = cv2.threshold(
    gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU
)
print("Otsu threshold selected:", otsu_value)

cv2.imshow("Grayscale", gray)
cv2.imshow("Fixed threshold", binary)
cv2.imshow("Otsu threshold", otsu)
cv2.waitKey(0)
cv2.destroyAllWindows()
