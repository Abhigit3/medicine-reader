
import cv2

from ocr import extract_text, extract_confident_words
from text_processor import find_medicine, find_all_dates


# Extract medicine text and identify the medicine
def read_medicine(image):

    text = extract_confident_words(
        image,
        psm=11,
        min_conf=60
    )

    medicine = find_medicine(text)

    return text, medicine


# Extract possible expiry dates
def read_expiry(image):

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    big = cv2.resize(
        gray,
        None,
        fx=3,
        fy=3,
        interpolation=cv2.INTER_CUBIC
    )

    text = ""

    for psm in (6, 7, 11):
        text += extract_text(big, psm) + " "

    dates = find_all_dates(text)

    return dates
