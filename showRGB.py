import cv2 as cv
import matplotlib.pyplot as plt

# 1 خواندن تصویر
img_bgr = cv.imread("a.webp")

# 2 نمایش با RGB
# تبدیل
img_rgb = cv.cvtColor(img_bgr, cv.COLOR_BGR2RGB)
# نمایش
plt.figure(figsize=(5, 5))
plt.imshow(img_rgb)
plt.title("RGB Image")
plt.axis("off")
plt.show()
