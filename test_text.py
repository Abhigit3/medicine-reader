import cv2
from ocr import variants, extract_text, extract_confident_words
from text_processor import find_medicine, find_expiry

image = cv2.imread("medicine.jpg")
v = variants(image)

name_text = extract_confident_words(v["original"], 11, 60)
expiry_text = extract_text(v["gray_2x"], 6)

result = find_medicine(name_text)
print("Medicine:", result[0]["name"] if result else "Not identified")
print("Score:", result[1] if result else "-")
print("Use:", result[0]["use"] if result else "Medicine information unavailable")
print("Expiry:", find_expiry(expiry_text) or "Not visible")

# Regex sanity checks (your photo has no expiry visible)
for t in ["EXP: 08/2027", "EXP DATE 08-27", "Expiry: AUG 2027", "random text"]:
    print(t, "->", find_expiry(t))