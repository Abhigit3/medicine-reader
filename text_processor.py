import re
from rapidfuzz import fuzz

# Temporary list. On Day 3 this moves into SQLite.
# Verify every "use" line from a reliable source before the final version.
MEDICINES = [
    {"name": "Paracetamol", "brands": ["Pacimol", "Dolo", "Crocin", "Calpol"],
     "use": "Fever and mild to moderate pain"},
    {"name": "Cetirizine", "brands": ["Cetzine", "Okacet"],
     "use": "Allergy symptoms such as sneezing and itching"},
    {"name": "Ibuprofen", "brands": ["Brufen", "Combiflam"],
     "use": "Pain and inflammation"},
]

def find_medicine(text, threshold=80):
    words = re.findall(r"[A-Za-z]+", text.lower())
    best = None
    for med in MEDICINES:
        for candidate in [med["name"]] + med["brands"]:
            for word in words:
                score = fuzz.ratio(candidate.lower(), word)
                if score >= threshold and (best is None or score > best[1]):
                    best = (med, score)
    return best  # (medicine, score) or None

MONTHS = "JAN|FEB|MAR|APR|MAY|JUN|JUL|AUG|SEP|OCT|NOV|DEC"
EXP_PATTERN = re.compile(
    r"EXP(?:IRY)?\.?\s*(?:DATE)?\s*[:\-]?\s*"
    r"((?:0?[1-9]|1[0-2])\s*[/\-.]\s*(?:20)?\d{2}"
    r"|(?:" + MONTHS + r")[A-Z]*\.?\s*[-/]?\s*(?:20)?\d{2})",
    re.IGNORECASE)

MONTH_NUM = {
    "JAN": 1, "FEB": 2, "MAR": 3, "APR": 4,
    "MAY": 5, "JUN": 6, "JUL": 7, "AUG": 8,
    "SEP": 9, "OCT": 10, "NOV": 11, "DEC": 12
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