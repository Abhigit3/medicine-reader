
from datetime import date
import calendar
import re

import cv2

from ocr import extract_text, extract_confident_words
from text_processor import find_medicine, find_expiry_date


def read_medicine(image):
    text = extract_confident_words(
        image,
        psm=11,
        min_conf=60
    )

    medicine = find_medicine(text)

    return text, medicine


def candidate_regions(gray):
    """
    Divide the image into overlapping horizontal bands.
    This helps isolate the expiry line from unrelated text.
    """

    height, width = gray.shape[:2]

    band_height = max(1, int(height * 0.35))
    step = max(1, int(height * 0.15))

    last_start = max(0, height - band_height)

    starts = list(range(0, last_start + 1, step))

    if not starts or starts[-1] != last_start:
        starts.append(last_start)

    regions = []

    for y in starts:
        region = gray[y:y + band_height, :]
        regions.append(region)

    return regions


def normalize_expiry(expiry):
    """
    Normalize spacing so equivalent OCR readings match.
    """

    expiry = expiry.strip().upper()
    expiry = re.sub(r"\s*([/.\-])\s*", r"\1", expiry)

    return expiry


def read_expiry(image):
    """
    Automatically scan overlapping image regions.
    Accept an expiry date only when at least two
    different regions independently detect it.
    """

    if image is None:
        return None

    if len(image.shape) == 2:
        gray = image.copy()
    else:
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    regions = candidate_regions(gray)

    # Each date stores the distinct regions that detected it.
    votes = {}

    for region_index, region in enumerate(regions):

        big = cv2.resize(
            region,
            None,
            fx=3,
            fy=3,
            interpolation=cv2.INTER_CUBIC
        )

        for psm in (6, 7, 11, 12):

            text = extract_text(big, psm)

            expiry = find_expiry_date(text)

            if expiry:
                expiry = normalize_expiry(expiry)

                if expiry not in votes:
                    votes[expiry] = set()

                votes[expiry].add(region_index)

    # Keep only dates detected in at least two distinct regions.
    reliable_dates = [
        expiry
        for expiry, detected_regions in votes.items()
        if len(detected_regions) >= 2
    ]

    # No reliable result, or conflicting reliable dates.
    if len(reliable_dates) != 1:
        return None

    return reliable_dates[0]


def get_expiry_status(expiry_text):

    if not expiry_text:
        return None

    months = {
        "JAN": 1, "FEB": 2, "MAR": 3,
        "APR": 4, "MAY": 5, "JUN": 6,
        "JUL": 7, "AUG": 8, "SEP": 9,
        "OCT": 10, "NOV": 11, "DEC": 12
    }

    numeric = re.search(
        r"(\d{1,2})\s*[/.\-]\s*(\d{2,4})",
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

