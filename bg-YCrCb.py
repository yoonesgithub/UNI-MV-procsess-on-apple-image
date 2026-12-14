import cv2

img = cv2.imread("a.webp")
if img is None:
    raise ValueError("Image not found!")

ycrcb = cv2.cvtColor(img, cv2.COLOR_BGR2YCrCb)

# استخراج کانال Cr (نقطه قوت YCrCb برای جداسازی رنگ قرمز)
_, cr, _ = cv2.split(ycrcb)

# جداسازی خودکار سیب‌ها از چوب فقط با همین یک کانال
_, mask = cv2.threshold(cr, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

# اعمال ماسک روی تصویر اصلی
result = cv2.bitwise_and(img, img, mask=mask)

h, w = img.shape[:2]
display_size = (360, int(h * 360 / w))

items = [("1. Cr Channel", cr), ("2. Mask", mask), ("3. Detected Apples", result)]
panels = []

for title, frame in items:
    if len(frame.shape) == 2:
        frame = cv2.cvtColor(frame, cv2.COLOR_GRAY2BGR)
    small = cv2.resize(frame, display_size)
    cv2.putText(small, title, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
    panels.append(small)

cv2.imshow("YCrCb Segmentation", cv2.hconcat(panels))
cv2.waitKey(0)
cv2.destroyAllWindows()
