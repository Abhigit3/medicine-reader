import cv2
from ocr import extract_text

for filename in ["strip1_crop.jpg", "strip3_crop.jpg"]:
    image = cv2.imread("test_images/" + filename)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    for scale in (2, 3, 4):
        big = cv2.resize(gray, None, fx=scale, fy=scale,
                         interpolation=cv2.INTER_CUBIC)
        for psm in (6, 7):
            print("\n#####", filename, "scale", scale, "psm", psm)
            print(extract_text(big, psm))