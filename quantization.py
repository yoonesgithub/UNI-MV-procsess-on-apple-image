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


