import pdfplumber

def extract_text_from_pdf(pdf_path):

    full_text = ""

    with pdfplumber.open(pdf_path) as pdf:

        if len(pdf.pages) == 0:
            return ""

        for page in pdf.pages:

            try:

                text = page.extract_text()

                if text:
                    full_text += text + "\n"

            except Exception:
                continue

    return full_text
