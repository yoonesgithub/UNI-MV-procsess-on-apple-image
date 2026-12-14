import cv2
import numpy as np

img = cv2.imread("a.webp")
if img is None:
    raise ValueError("Image not found!")

hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

# بازه‌های رنگ قرمز در فضای HSV
mask1 = cv2.inRange(hsv, np.array([0, 70, 50]), np.array([10, 255, 255]))
mask2 = cv2.inRange(hsv, np.array([170, 70, 50]), np.array([179, 255, 255]))
mask = mask1 | mask2

result = cv2.bitwise_and(img, img, mask=mask)

h, w = img.shape[:2]
display_size = (400, int(h * 400 / w))

items = [("HSV Mask", mask), ("HSV Result", result)]
panels = []

for title, frame in items:
    if len(frame.shape) == 2:
        frame = cv2.cvtColor(frame, cv2.COLOR_GRAY2BGR)
    small = cv2.resize(frame, display_size)
    cv2.putText(small, title, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
    panels.append(small)

cv2.imshow("HSV Segmentation", cv2.hconcat(panels))
cv2.waitKey(0)
cv2.destroyAllWindows()
