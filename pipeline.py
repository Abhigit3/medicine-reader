from datetime import date
import calendar

import cv2

from ocr import extract_text, extract_confident_words
from text_processor import (
    find_medicine,
    find_all_dates,
    find_expiry_date
)


def read_medicine(image):
    text = extract_confident_words(
        image,
        psm=11,
        min_conf=60
    )

    medicine = find_medicine(text)

    return text, medicine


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

    expiry = find_expiry_date(text)

    return expiry
def get_expiry_status(expiry_text):
    import re
    import calendar
    from datetime import date

    if not expiry_text:
        return None

    months = {
        "JAN": 1, "FEB": 2, "MAR": 3,
        "APR": 4, "MAY": 5, "JUN": 6,
        "JUL": 7, "AUG": 8, "SEP": 9,
        "OCT": 10, "NOV": 11, "DEC": 12
    }

    numeric = re.search(
        r"(\d{1,2})\s*[/\-.]\s*(\d{2,4})",
        expiry_text
    )

    named = re.search(
        r"(JAN|FEB|MAR|APR|MAY|JUN|JUL|AUG|SEP|OCT|NOV|DEC)[A-Z]*\.?\s*[-/]?\s*(\d{2,4})",
        expiry_text,
        re.IGNORECASE
    )

    if numeric:
        month = int(numeric.group(1))
        year = int(numeric.group(2))
    elif named:
        month = months[named.group(1).upper()[:3]]
        year = int(named.group(2))
    else:
        return None

    if year < 100:
        year += 2000

    if not 1 <= month <= 12:
        return None

    last_day = calendar.monthrange(year, month)[1]
    expiry_date = date(year, month, last_day)

    days_left = (expiry_date - date.today()).days

    if days_left < 0:
        return "Expired"
    elif days_left <= 60:
        return "Expiring soon"
    else:
        return "Not expired"
