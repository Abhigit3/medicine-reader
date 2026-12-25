import cv2
from ocr import variants, extract_text, extract_confident_words

image = cv2.imread("medicine.jpg")

for name, img in variants(image).items():
    print("=====", name)
    print("-- psm 6 (all text) --")
    print(extract_text(img, 6))
    print("-- psm 11, confident words only --")
    print(extract_confident_words(img, 11, 60))