import cv2 as cv

# 1. خواندن تصویر
img_bgr = cv.imread("a.webp")

# 2. نمایش ابعاد تصویر
print(img_bgr.shape)

height, width, channels = img_bgr.shape

# 3. محاسبه حجم خام تصویر
bytes_per_channel = img_bgr.dtype.itemsize

raw_bytes = height * width * channels * bytes_per_channel
raw_bits = raw_bytes * 8

# 4. تبدیل واحدها
raw_kb = raw_bytes / 1024
raw_mb = raw_kb / 1024

print(f"Image size:")
print(f"{raw_bits:,} bits")
print(f"{raw_bytes:,} bytes")
print(f"{raw_kb:.2f} KB")
print(f"{raw_mb:.2f} MB")
