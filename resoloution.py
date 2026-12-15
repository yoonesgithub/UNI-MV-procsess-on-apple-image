import cv2 as cv
import matplotlib.pyplot as plt


def show_resolution_comparison(img, title):
    height, width = img.shape[:2]

    factors = [1, 4, 8, 16]

    fig, axes = plt.subplots(1, 4, figsize=(16, 4))

    for ax, f in zip(axes, factors):

        small = cv.resize(img, (width // f, height // f), interpolation=cv.INTER_AREA)

        display_img = cv.resize(small, (width, height), interpolation=cv.INTER_NEAREST)

        ax.imshow(display_img)
        ax.set_title(f"Resolution: {width//f}x{height//f}")
        ax.axis("off")

    plt.suptitle(title)
    plt.tight_layout()
    plt.show()


# Read image
img_bgr = cv.imread("a.webp")

if img_bgr is None:
    raise ValueError("Image not found!")

# Convert color spaces
img_rgb = cv.cvtColor(img_bgr, cv.COLOR_BGR2RGB)
# img_hsv = cv.cvtColor(img_bgr, cv.COLOR_BGR2HSV)
# img_ycrcb = cv.cvtColor(img_bgr, cv.COLOR_BGR2YCrCb)

# Run separately
show_resolution_comparison(img_rgb, "RGB Resolution")
# show_resolution_comparison(img_hsv, "HSV Resolution")
# show_resolution_comparison(img_ycrcb, "YCrCb Resolution")
