import cv2

img = cv2.imread("D:/CV_Tasks/Images/measurement_board.png")
if img is None:
    raise FileNotFoundError("D:/CV_Tasks/Images/measurement_board.png")

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
# Invert threshold so the blue object (dark in grayscale) is foreground
_, mask = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY_INV)

contours, _ = cv2.findContours(
    mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
)
output = img.copy()

for contour in contours:
    area = cv2.contourArea(contour)
    if area < 1000:  # ignore small marks/noise
        continue
    x, y, w, h = cv2.boundingRect(contour)
    perimeter = cv2.arcLength(contour, True)
    cv2.rectangle(output, (x, y), (x+w, y+h), (0, 180, 0), 3)
    cv2.putText(output, f"{w}px x {h}px", (x, y-12),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 0), 2)
    print(f"Width={w}px, Height={h}px, Area={area:.0f}px^2, "
          f"Perimeter={perimeter:.1f}px")

cv2.imshow("Measured object", output)
cv2.imshow("Foreground mask", mask)
try:
    while True:
        key = cv2.waitKey(30) & 0xFF
        if key in (27, ord("q")):
            break
except KeyboardInterrupt:
    pass
finally:
    cv2.destroyAllWindows()

# Real-world measurement:
# If a known reference is 100 pixels wide and represents 2 cm,
# pixels_per_cm = 100 / 2 = 50. Then object_width_cm = w / 50.
