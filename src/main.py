import os
import pandas as pd
from src.pdf_reader import read_pdf
from src.extractor import extract_invoice_data

INPUT_FOLDER = "input_pdfs"
OUTPUT_FILE = "reports/invoice_output.csv"

def process_invoices():
    results = []

    for file in os.listdir(INPUT_FOLDER):
        if file.endswith(".pdf"):
            path = os.path.join(INPUT_FOLDER, file)
            print(f"Processing {file}...")

            text = read_pdf(path)
            data = extract_invoice_data(text)
            data["file_name"] = file
            results.append(data)

    df = pd.DataFrame(results)
    df.to_csv(OUTPUT_FILE, index=False)

    print("All invoices processed successfully.")

if __name__ == "__main__":
    process_invoices()
