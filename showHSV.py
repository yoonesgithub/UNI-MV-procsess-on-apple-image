import cv2 as cv
import matplotlib.pyplot as plt

# 1 خواندن تصویر
img_bgr = cv.imread("a.webp")
img_hsv = cv.cvtColor(img_bgr, cv.COLOR_BGR2HSV)
H, S, V = cv.split(img_hsv)
# تبدیل به hsv
# و نمایش کانال ها به صورت مجزا
fig, axes = plt.subplots(1, 3, figsize=(15, 4))
for ax, ch, title in zip(axes, [H, S, V], ["Hue (H)", "Saturation (S)", "Value (V)"]):
    ax.imshow(ch, cmap="gray")
    ax.set_title(title)
    ax.axis("off")
plt.suptitle("HSV Channels")
plt.show()
