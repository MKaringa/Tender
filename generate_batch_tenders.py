import csv
import requests
import os

# FastAPI endpoint
URL = "http://127.0.0.1:9000/generate-tender"

# Make sure generated_tenders folder exists
os.makedirs("generated_tenders", exist_ok=True)

# Read tenders from CSV
with open("tenders.csv", newline="", encoding="utf-8") as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        tender_data = {
            "title": row["title"],
            "description": row["description"],
            "requirements": row["requirements"],
            "deadline": row["deadline"]
        }

        try:
            response = requests.post(URL, json=tender_data)
            data = response.json()

            if "error" in data:
                print(f"Error generating tender '{row['title']}': {data['error']}")
            else:
                print(f"\n--- Tender Generated: {row['title']} ---")
                print(data["tender"])
                print("Saved to file:", data["saved_file"])

        except Exception as e:
            print(f"Failed to connect for tender '{row['title']}':", e)
