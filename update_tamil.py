import sqlite3

conn = sqlite3.connect("medicine.db")
cursor = conn.cursor()

translations = [
    (
        "பாராசிட்டமால்",
        "காய்ச்சல் மற்றும் லேசான முதல் மிதமான வலியைக் குறைக்கப் பயன்படுகிறது.",
        "Paracetamol"
    ),
    (
        "செடிரிசின்",
        "தும்மல் மற்றும் அரிப்பு போன்ற ஒவ்வாமை அறிகுறிகளைக் குறைக்கப் பயன்படுகிறது.",
        "Cetirizine"
    ),
    (
        "ஐபுபுரோஃபென்",
        "வலி மற்றும் வீக்கத்தைக் குறைக்கப் பயன்படுகிறது.",
        "Ibuprofen"
    ),
    (
        "அமோக்சிசிலின்",
        "சில வகையான பாக்டீரியா தொற்றுகளுக்கு சிகிச்சையளிக்கப் பயன்படும் ஆன்டிபயாட்டிக் மருந்து.",
        "Amoxicillin"
    ),
    (
        "ஒமேப்ரசோல்",
        "வயிற்றில் சுரக்கும் அமிலத்தின் அளவைக் குறைக்கப் பயன்படுகிறது.",
        "Omeprazole"
    ),
    (
        "மெட்ஃபார்மின்",
        "வகை 2 நீரிழிவு நோயில் இரத்த சர்க்கரை அளவைக் கட்டுப்படுத்த உதவுகிறது.",
        "Metformin"
    ),
    (
        "அம்லோடிபின்",
        "உயர் இரத்த அழுத்தம் மற்றும் சில வகையான நெஞ்சுவலிகளுக்கு சிகிச்சையளிக்கப் பயன்படுகிறது.",
        "Amlodipine"
    ),
    (
        "அசித்ரோமைசின்",
        "சில வகையான பாக்டீரியா தொற்றுகளுக்கு சிகிச்சையளிக்கப் பயன்படும் ஆன்டிபயாட்டிக் மருந்து.",
        "Azithromycin"
    ),
    (
        "மாண்டெலுகாஸ்ட்",
        "ஆஸ்துமா அறிகுறிகளைக் கட்டுப்படுத்தவும் ஒவ்வாமை மூக்கழற்சி அறிகுறிகளைக் குறைக்கவும் பயன்படுகிறது.",
        "Montelukast"
    ),
    (
        "பான்டோப்ரசோல்",
        "வயிற்றில் சுரக்கும் அமிலத்தின் அளவைக் குறைக்கப் பயன்படுகிறது.",
        "Pantoprazole"
    )
]

for name_ta, general_use_ta, medicine_name in translations:
    cursor.execute(
        """
        UPDATE medicines
        SET name_ta = ?, general_use_ta = ?
        WHERE LOWER(name) = LOWER(?)
        """,
        (name_ta, general_use_ta, medicine_name)
    )

conn.commit()

print("Tamil translations added successfully.")

cursor.execute(
    "SELECT name, name_ta, general_use_ta FROM medicines"
)

for row in cursor.fetchall():
    print(row)

conn.close()