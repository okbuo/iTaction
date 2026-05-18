import os
import sys

from app.pdf_extractor import extract_text_from_pdf
from app.ocr_extractor import extract_text_with_ocr
from app.statement_parser import parse_statement_regex
from app.ai_parser import parse_statement_ai
from app.json_cleaner import clean_ai_json
from app.exporter import export_to_json
from app.exporter import export_to_csv

UPLOADS_FOLDER = "uploads"

def create_folders():

    folders = [
        "uploads",
        "extracted",
        "output"
    ]

    for folder in folders:
        os.makedirs(folder, exist_ok=True)

def get_pdf_files():

    files = []

    for file in os.listdir(UPLOADS_FOLDER):

        if file.lower().endswith(".pdf"):
            files.append(file)

    return files

def choose_pdf():

    pdf_files = get_pdf_files()

    if len(pdf_files) == 0:

        print("\nERROR:")
        print("No PDF files found in uploads/")

        print("\nAdd PDF files here:")
        print("uploads/yourfile.pdf")

        sys.exit(1)

    print("\nAvailable PDF files:\n")

    for i, pdf in enumerate(pdf_files, start=1):
        print(f"{i}. {pdf}")

    while True:

        try:

            choice = input("\nChoose PDF number: ")

            choice = int(choice)

            if 1 <= choice <= len(pdf_files):

                selected = pdf_files[choice - 1]

                return os.path.join(
                    UPLOADS_FOLDER,
                    selected
                )

            print("Invalid number.")

        except ValueError:
            print("Enter a valid number.")

def extract_text(pdf_path):

    print(f"\nExtracting text from: {pdf_path}")

    try:

        text = extract_text_from_pdf(pdf_path)

        if text.strip():
            return text

        print("No text found.")
        print("Trying OCR...")

        return extract_text_with_ocr(pdf_path)

    except Exception as e:

        print("\nPDF extraction failed:")
        print(str(e))

        print("\nTrying OCR...")

        try:
            return extract_text_with_ocr(pdf_path)

        except Exception as ocr_error:

            print("\nOCR failed:")
            print(str(ocr_error))

            sys.exit(1)

def save_extracted_text(text):

    with open(
        "extracted/statement.txt",
        "w",
        encoding="utf-8"
    ) as f:

        f.write(text)

def parse_transactions(text):

    print("\nTrying regex parser...")

    try:

        transactions = parse_statement_regex(text)

        if len(transactions) > 0:

            print(f"Regex parser found {len(transactions)} transactions")

            return transactions

        print("Regex parser failed.")
        print("Using AI parser...")

    except Exception as e:

        print("Regex parser error:")
        print(str(e))

    try:

        ai_response = parse_statement_ai(text)

        transactions = clean_ai_json(ai_response)

        print(f"AI parser found {len(transactions)} transactions")

        return transactions

    except Exception as e:

        print("\nAI parser failed:")
        print(str(e))

        sys.exit(1)

def main():

    print("\n=== AI BANK STATEMENT PARSER ===")

    create_folders()

    pdf_path = choose_pdf()

    text = extract_text(pdf_path)

    if not text.strip():

        print("\nERROR:")
        print("No text could be extracted.")

        sys.exit(1)

    save_extracted_text(text)

    transactions = parse_transactions(text)

    if len(transactions) == 0:

        print("\nNo transactions found.")

        sys.exit(1)

    export_to_json(transactions)
    export_to_csv(transactions)

    print("\nSUCCESS")

    print("\nFiles created:")
    print("output/transactions.json")
    print("output/transactions.csv")
    print("extracted/statement.txt")

if __name__ == "__main__":
    main()
