import cv2
import numpy as np

img = cv2.imread("images/sample_objects.png")
if img is None:
    raise FileNotFoundError("Check images/sample_objects.png")

hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

# Example HSV range for red. Red wraps around the hue scale,
# so use two ranges and combine them.
lower_red_1 = np.array([0, 100, 70])
upper_red_1 = np.array([10, 255, 255])
lower_red_2 = np.array([170, 100, 70])
upper_red_2 = np.array([179, 255, 255])

mask1 = cv2.inRange(hsv, lower_red_1, upper_red_1)
mask2 = cv2.inRange(hsv, lower_red_2, upper_red_2)
red_mask = cv2.bitwise_or(mask1, mask2)

result = cv2.bitwise_and(img, img, mask=red_mask)
contours, _ = cv2.findContours(
    red_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
)

for c in contours:
    if cv2.contourArea(c) < 500:
        continue
    x, y, w, h = cv2.boundingRect(c)
    cv2.rectangle(result, (x, y), (x+w, y+h), (0, 255, 0), 3)
    cv2.putText(result, "RED", (x, y-10),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)

print("Red objects detected:", sum(cv2.contourArea(c) >= 500 for c in contours))
cv2.imshow("Red mask", red_mask)
cv2.imshow("Red objects", result)
cv2.waitKey(0)
cv2.destroyAllWindows()
