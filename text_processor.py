
import re
from rapidfuzz import fuzz
from database import get_all_medicines


# Identify medicine using the SQLite database
def find_medicine(text, threshold=80):
    words = re.findall(r"[A-Za-z]+", text.lower())

    medicines = get_all_medicines()
    best = None

    for med in medicines:
        name = med[1]
        brands = med[2] or ""

        candidates = [name] + brands.split(",")

        for candidate in candidates:
            candidate = candidate.strip()

            for word in words:
                score = fuzz.ratio(candidate.lower(), word)

                if score >= threshold:
                    if best is None or score > best[1]:
                        best = (med, score)

    return best


# Expiry date detection
MONTHS = "JAN|FEB|MAR|APR|MAY|JUN|JUL|AUG|SEP|OCT|NOV|DEC"

EXP_PATTERN = re.compile(
    r"EXP(?:IRY)?\.?\s*(?:DATE)?\s*[:\-]?\s*"
    r"((?:0?[1-9]|1[0-2])\s*[/\-.]\s*(?:20)?\d{2}"
    r"|(?:" + MONTHS + r")[A-Z]*\.?\s*[-/]?\s*(?:20)?\d{2})",
    re.IGNORECASE
)

MONTH_NUM = {
    "JAN": 1, "FEB": 2, "MAR": 3, "APR": 4,
    "MAY": 5, "JUN": 6, "JUL": 7,
    "AUG": 8, "SEP": 9, "OCT": 10,
    "NOV": 11, "DEC": 12
}


def convert_year(year):
    year = int(year)
    return 2000 + year if year < 100 else year


def find_all_dates(text):
    found = set()

    # Format: 03/2027 or 03-27
    for match in re.finditer(
        r"(?<!\d)(0?[1-9]|1[0-2])\s*[/\-.]\s*((?:20)?\d{2})(?!\d)",
        text
    ):
        found.add((convert_year(match.group(2)), int(match.group(1))))

    # Format: 2027-03 or 2027/03
    for match in re.finditer(
        r"(?<!\d)(20\d{2})\s*[/\-.]\s*(0?[1-9]|1[0-2])(?!\d)",
        text
    ):
        found.add((int(match.group(1)), int(match.group(2))))

    # Format: AUG 2027 or AUG-27
    for match in re.finditer(
        r"(JAN|FEB|MAR|APR|MAY|JUN|JUL|AUG|SEP|OCT|NOV|DEC)"
        r"[A-Z]*\.?\s*[-/.]?\s*((?:20)?\d{2})(?!\d)",
        text,
        re.IGNORECASE
    ):
        month = match.group(1).upper()
        found.add((convert_year(match.group(2)), MONTH_NUM[month]))

    return sorted(
        (year, month)
        for year, month in found
        if 2019 <= year <= 2040
    )
def find_expiry_date(text):
    match = EXP_PATTERN.search(text)

    if match:
        return match.group(1)

    return None