import cv2
import numpy as np

img = cv2.imread("a.webp")
if img is None:
    raise ValueError("Image not found!")

rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
r, _, _ = cv2.split(rgb)

# بازه رنگ قرمز در فضای RGB (قرمز بالا، سبز و آبی پایین)
mask = cv2.inRange(rgb, np.array([120, 0, 0]), np.array([255, 90, 90]))

result = cv2.bitwise_and(img, img, mask=mask)

h, w = img.shape[:2]
display_size = (360, int(h * 360 / w))

items = [("1. Red Channel", r), ("2. RGB Mask", mask), ("3. RGB Result", result)]
panels = []

for title, frame in items:
    if len(frame.shape) == 2:
        frame = cv2.cvtColor(frame, cv2.COLOR_GRAY2BGR)
    small = cv2.resize(frame, display_size)
    cv2.putText(small, title, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
    panels.append(small)

cv2.imshow("RGB Segmentation", cv2.hconcat(panels))
cv2.waitKey(0)
cv2.destroyAllWindows()
