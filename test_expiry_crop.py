import cv2
import re
from ocr import expiry_variants, extract_text

LOOSE = re.compile(
    r"(?:0?[1-9]|1[0-2])\s*[/\-.]\s*(?:20)?\d{2}"
    r"|(?:JAN|FEB|MAR|APR|MAY|JUN|JUL|AUG|SEP|OCT|NOV|DEC)[A-Z]*\.?\s*[-/]?\s*(?:20)?\d{2}",
    re.IGNORECASE)

ROTATIONS = {0: None, 90: cv2.ROTATE_90_CLOCKWISE,
             180: cv2.ROTATE_180, 270: cv2.ROTATE_90_COUNTERCLOCKWISE}

for filename in ["strip1_crop.jpg", "strip2_crop.jpg", "strip3_crop.jpg"]:
    image = cv2.imread("test_images/" + filename)
    if image is None:
        print(filename, "not found")
        continue
    print("\n#####", filename)
    for vname, img in expiry_variants(image).items():
        for angle, code in ROTATIONS.items():
            rot = img if code is None else cv2.rotate(img, code)
            for psm in (6, 7, 11):
                text = extract_text(rot, psm)
                hits = LOOSE.findall(text)
                if hits:
                    print(vname, angle, "psm", psm, "->", hits)