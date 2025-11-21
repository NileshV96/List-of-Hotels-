# hotel_pdf_loader.py

import os
import json
import pdfplumber

HOTEL_DATA_JSON = "hotel_data/hotel_data.json"

def load_pdfs(pdf_folder="hotel_data"):
    """
    Reads all PDFs in hotel_data/ folder and converts to structured data.
    Saves as JSON for tools to use.
    """
    hotels = []

    for filename in os.listdir(pdf_folder):
        if filename.endswith(".pdf"):
            pdf_path = os.path.join(pdf_folder, filename)
            with pdfplumber.open(pdf_path) as pdf:
                for page in pdf.pages:
                    text = page.extract_text()
                    # Simple parsing: expect each line like "HotelName | City | Rating"
                    for line in text.split("\n"):
                        parts = [p.strip() for p in line.split("|")]
                        if len(parts) == 3:
                            name, city, rating = parts
                            hotels.append({
                                "name": name,
                                "city": city,
                                "rating": int(rating)
                            })

    # Save structured data
    os.makedirs(pdf_folder, exist_ok=True)
    with open(HOTEL_DATA_JSON, "w") as f:
        json.dump({"hotels": hotels}, f, indent=2)

    return hotels

def load_hotel_data():
    """
    Loads structured hotel data from JSON.
    """
    if not os.path.exists(HOTEL_DATA_JSON):
        return load_pdfs()
    import json
    with open(HOTEL_DATA_JSON, "r") as f:
        data = json.load(f)
    return data.get("hotels", [])
