import cv2 as cv
import matplotlib.pyplot as plt

# 1 خواندن تصویر
img_bgr = cv.imread("a.webp")
img_hsv = cv.cvtColor(img_bgr, cv.COLOR_BGR2HSV)
H, S, V = cv.split(img_hsv)


img_ycrcb = cv.cvtColor(img_bgr, cv.COLOR_BGR2YCrCb)
Y, Cr, Cb = cv.split(img_ycrcb)

fig, axes = plt.subplots(1, 3, figsize=(15, 4))
for ax, ch, title in zip(
    axes, [Y, Cr, Cb], ["Luminance (Y)", "Red-diff (Cr)", "Blue-diff (Cb)"]
):
    ax.imshow(ch, cmap="gray")
    ax.set_title(title)
    ax.axis("off")
plt.suptitle("YCrCb Channels")
plt.show()
