import requests
import os
import pandas as pd
import time
import csv

# FastAPI endpoint
URL = "http://127.0.0.1:9000/generate-tender"

# Paths
EXCEL_FILE = "tenders.csv"
OUTPUT_FOLDER = "generated_tenders"
LOG_FILE = "batch_log.csv"

# Make sure output folder exists
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# Load tenders from Excel
df = pd.read_excel(EXCEL_FILE, engine="openpyxl")


# Prepare log file
if not os.path.exists(LOG_FILE):
    with open(LOG_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["title", "status", "saved_file", "error_message"])

# Generate tenders
for index, row in df.iterrows():
    tender_data = {
        "title": row["title"],
        "description": row["description"],
        "requirements": row["requirements"],
        "deadline": row["deadline"]
    }

    success = False
    attempts = 0
    max_attempts = 3
    error_message = ""

    while not success and attempts < max_attempts:
        try:
            response = requests.post(URL, json=tender_data, timeout=30)
            data = response.json()

            if "error" in data:
                error_message = data["error"]
                attempts += 1
                print(f"Error generating '{row['title']}' (attempt {attempts}): {error_message}")
                time.sleep(2)  # wait before retry
            else:
                # Success
                print(f"\n--- Tender Generated: {row['title']} ---")
                print(data["tender"])
                print("Saved to file:", data["saved_file"])
                success = True
                error_message = ""

        except Exception as e:
            attempts += 1
            error_message = str(e)
            print(f"Failed attempt {attempts} for '{row['title']}': {error_message}")
            time.sleep(2)

    # Log result
    with open(LOG_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        status = "success" if success else "failed"
        writer.writerow([row["title"], status, data.get("saved_file", ""), error_message])
