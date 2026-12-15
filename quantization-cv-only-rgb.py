import cv2 as cv
import numpy as np


def quantize_image(image, bits):
    levels = 2**bits
    quantization_step = 256 / levels
    quantization_indices = np.floor(image / quantization_step)
    reconstruction_step = 255 / (levels - 1)
    quantized_image = quantization_indices * reconstruction_step
    return quantized_image.astype(np.uint8)


img_bgr = cv.imread("a.webp")
if img_bgr is None:
    raise ValueError("Image not found!")

# تبدیل صریح به فضای RGB
img_rgb = cv.cvtColor(img_bgr, cv.COLOR_BGR2RGB)

h, w = img_bgr.shape[:2]
display_size = (w // 2, h // 2)


panels = []
for b in [8, 4, 2, 1]:
    q_rgb = quantize_image(img_rgb, b)
    # تبدیل برگشتی به BGR برای نمایش رنگی صحیح در OpenCV
    q_bgr = cv.cvtColor(q_rgb, cv.COLOR_RGB2BGR)
    quantizedFrame = cv.resize(q_bgr, display_size)
    cv.putText(
        quantizedFrame,
        f"{b}-bit ({2**b} lvls)",
        (10, 30),
        cv.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0, 255, 0),
        2,
    )
    panels.append(quantizedFrame)

cv.imshow("Quantization Comparison - RGB", cv.hconcat(panels))
cv.waitKey(0)
cv.destroyAllWindows()
