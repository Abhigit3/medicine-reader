import cv2
import pytesseract

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def variants(image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    big = cv2.resize(gray, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
    return {"original": image, "gray": gray, "gray_2x": big}

def extract_text(img, psm=6):
    return pytesseract.image_to_string(img, config=f"--oem 3 --psm {psm}")

def extract_confident_words(img, psm=11, min_conf=60):
    data = pytesseract.image_to_data(
        img, config=f"--oem 3 --psm {psm}",
        output_type=pytesseract.Output.DICT)
    words = []
    for text, conf in zip(data["text"], data["conf"]):
        if text.strip() and float(conf) >= min_conf:
            words.append(text)
    return " ".join(words)
def expiry_variants(image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    big = cv2.resize(gray, None, fx=3, fy=3, interpolation=cv2.INTER_CUBIC)
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8)).apply(big)
    blur = cv2.GaussianBlur(clahe, (3, 3), 0)
    adaptive = cv2.adaptiveThreshold(
        blur, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY, 31, 15)
    return {"big": big, "clahe": clahe,
            "adaptive": adaptive, "inverted": cv2.bitwise_not(adaptive)}