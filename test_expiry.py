import cv2
from pipeline import read_expiry

images = [
    "strip1_crop.jpg",
    "strip2_crop.jpg",
    "strip3_crop.jpg"
]

for filename in images:
    image = cv2.imread("test_images/" + filename)

    print("\nImage:", filename)

    if image is None:
        print("Image not found!")
        continue

    dates = read_expiry(image)

    if dates:
        for year, month in dates:
            print(f"Detected: {month:02d}/{year}")
    else:
        print("No dates detected.")