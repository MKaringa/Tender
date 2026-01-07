import requests

# FastAPI endpoint
URL = "http://127.0.0.1:9000/generate-tender"

# Prompt user for tender details
print("=== Tender AI Generator ===\n")
title = input("Enter tender title: ").strip()
description = input("Enter tender description: ").strip()
requirements = input("Enter tender requirements: ").strip()
deadline = input("Enter tender deadline (YYYY-MM-DD): ").strip()

tender_data = {
    "title": title,
    "description": description,
    "requirements": requirements,
    "deadline": deadline
}

try:
    response = requests.post(URL, json=tender_data)
    data = response.json()

    if "error" in data:
        print("\nError:", data["error"])
    else:
        print("\n--- Generated Tender ---\n")
        print(data["tender"])
        print("\nSaved to file:", data["saved_file"])

except Exception as e:
    print("Failed to connect to the Tender AI server:", e)
