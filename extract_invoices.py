import os
import re
import pdfplumber
import pandas as pd

INVOICE_FOLDER = "invoices"
OUTPUT_FILE = "output.csv"


def extract_text_from_pdf(pdf_path: str) -> str:
    """Extract text from digital PDF."""
    text = ""
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""
    return text


def extract_invoice_data(text: str) -> dict:
    """Extract invoice data using regex patterns."""

    invoice_number = re.search(r"Invoice Number:\s*(\S+)", text)
    date = re.search(r"Date:\s*([0-9\-\/]+)", text)
    vendor = re.search(r"Vendor:\s*(.+)", text)
    total = re.search(r"Total Amount:\s*\$?([\d,]+\.\d{2})", text)

    return {
        "invoice_number": invoice_number.group(1) if invoice_number else "",
        "date": date.group(1) if date else "",
        "vendor_name": vendor.group(1).strip() if vendor else "",
        "total_amount": total.group(1) if total else ""
    }


def main():
    results = []

    for file in os.listdir(INVOICE_FOLDER):
        if file.endswith(".pdf"):
            path = os.path.join(INVOICE_FOLDER, file)
            print(f"Processing {file}...")

            text = extract_text_from_pdf(path)

            if not text.strip():
                print(f"No text found in {file}")
                continue

            data = extract_invoice_data(text)
            results.append(data)

    if results:
        df = pd.DataFrame(results)
        df.to_csv(OUTPUT_FILE, index=False)
        print("✅ Extraction complete! CSV generated.")
    else:
        print("No invoices processed.")


if __name__ == "__main__":
    main()
