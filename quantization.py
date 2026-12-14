import cv2 as cv
import matplotlib.pyplot as plt
import numpy as np


def quantize_image(image, bits):

    # 1. Number of available levels
    levels = 2**bits

    # 2. Size of each input range
    quantization_step = 256 / levels

    # 3. Find the quantization level of each pixel
    quantization_indices = np.floor(image / quantization_step)

    # 4. Calculate reconstruction step
    reconstruction_step = 255 / (levels - 1)

    # 5. Reconstruct pixel values
    quantized_image = quantization_indices * reconstruction_step

    return quantized_image.astype(np.uint8)


def show_quantization_comparison(img, title):

    bit_depths = [8, 4, 2, 1]
    fig, axes = plt.subplots(1, len(bit_depths), figsize=(16, 4))
    for ax, b in zip(axes, bit_depths):
        q_img = quantize_image(img, b)
        ax.imshow(q_img)
        ax.set_title(f"{b}-bit ({2**b} levels/ch)")
        ax.axis("off")
    plt.suptitle(f"Quantization Depth Comparison ({title})")
    plt.show()


# Read image
img_bgr = cv.imread("a.webp")
print(img_bgr)
if img_bgr is None:
    raise ValueError("Image not found!")

# Convert color spaces
img_rgb = cv.cvtColor(img_bgr, cv.COLOR_BGR2RGB)
img_hsv = cv.cvtColor(img_bgr, cv.COLOR_BGR2HSV)
img_ycrcb = cv.cvtColor(img_bgr, cv.COLOR_BGR2YCrCb)

# Run separately
show_quantization_comparison(img_rgb, "RGB Resolution")
show_quantization_comparison(img_hsv, "HSV Resolution")
show_quantization_comparison(img_ycrcb, "YCrCb Resolution")
