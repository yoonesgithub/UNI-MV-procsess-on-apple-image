import cv2 as cv

img = cv.imread("a.webp")

if img is None:
    raise ValueError("Image not found!")

h, w = img.shape[:2]
factor = 16

# Downsampling
small = cv.resize(img, (w // factor, h // factor), interpolation=cv.INTER_AREA)

# Upscaling methods
methods = [
    ("INTER_NEAREST", cv.INTER_NEAREST),
    ("INTER_LINEAR", cv.INTER_LINEAR),
    ("INTER_CUBIC", cv.INTER_CUBIC),
    ("INTER_LANCZOS4", cv.INTER_LANCZOS4),
]
panels = []
display_size = (w // 2, h // 2)
for title, method in methods:
    enlarged = cv.resize(small, (w, h), interpolation=method)
    frame = cv.resize(enlarged, display_size)
    cv.putText(frame, title, (10, 30), cv.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
    panels.append(frame)

cv.imshow(title, cv.hconcat(panels))
cv.waitKey(0)
cv.destroyAllWindows()
