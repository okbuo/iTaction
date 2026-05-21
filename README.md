# iTaction

AI-powered bank statement parser built with Python.

iTaction extracts transactions from PDF bank statements using:
- PDF text extraction
- OCR support
- Regex parsing
- AI-powered parsing fallback
- CSV and JSON exporting

The system is designed to support multiple bank formats and can easily scale into a complete AI financial analytics platform.

GitHub:
https://github.com/okbuo

------------------------------------------------------------
FEATURES
------------------------------------------------------------

CORE FEATURES

- Read PDF bank statements
- OCR support for scanned PDFs
- Automatic transaction extraction
- Regex parser
- AI-powered parser fallback
- CSV export
- JSON export
- Multi-bank support
- Automatic PDF selector
- Error handling and validation
- Production-style architecture

AI FEATURES

- Intelligent transaction extraction
- Flexible parsing for different banks
- Automatic formatting cleanup
- AI fallback when regex fails

EXPORT FEATURES

- Export to CSV
- Export to JSON
- Save extracted raw text

------------------------------------------------------------
PROJECT STRUCTURE
------------------------------------------------------------

iTaction/
│
├── main.py
├── requirements.txt
├── README.md
│
├── uploads/
│   └── your_statement.pdf
│
├── extracted/
│   └── statement.txt
│
├── output/
│   ├── transactions.json
│   └── transactions.csv
│
└── app/
    ├── __init__.py
    ├── ai_parser.py
    ├── exporter.py
    ├── json_cleaner.py
    ├── models.py
    ├── ocr_extractor.py
    ├── pdf_extractor.py
    ├── statement_parser.py
    └── utils.py

------------------------------------------------------------
INSTALLATION
------------------------------------------------------------

1. Clone Repository

git clone https://github.com/okbuo/iTaction.git

cd iTaction

------------------------------------------------------------

2. Install Dependencies

pip install -r requirements.txt

------------------------------------------------------------
REQUIREMENTS
------------------------------------------------------------

Recommended Python Version:

Python 3.10+

------------------------------------------------------------

Required Packages:

pdfplumber
openai
pandas
pytesseract
pdf2image
pillow

------------------------------------------------------------
OCR REQUIREMENTS
------------------------------------------------------------

OCR is required for scanned/image-based PDFs.

------------------------------------------------------------
FEDORA
------------------------------------------------------------

sudo dnf install tesseract

sudo dnf install poppler-utils

------------------------------------------------------------
UBUNTU / DEBIAN
------------------------------------------------------------

sudo apt install tesseract-ocr

sudo apt install poppler-utils

------------------------------------------------------------
WINDOWS
------------------------------------------------------------

Install:
- Tesseract OCR
- Poppler

Add both to PATH.

------------------------------------------------------------
OPENAI SETUP
------------------------------------------------------------

AI parsing requires an OpenAI API key.

Create one here:

https://platform.openai.com/

------------------------------------------------------------

Open:

app/ai_parser.py

Replace:

api_key="YOUR_OPENAI_API_KEY"

With:

api_key="YOUR_REAL_API_KEY"

------------------------------------------------------------
USAGE
------------------------------------------------------------

1. Add PDF Files

Place PDFs inside:

uploads/

Example:

uploads/
 ├── revolut.pdf
 ├── paypal.pdf
 └── santander.pdf

------------------------------------------------------------

2. Run Application

python main.py

------------------------------------------------------------

3. Select PDF

Example:

=== AI BANK STATEMENT PARSER ===

Available PDF files:

1. revolut.pdf
2. santander.pdf
3. paypal.pdf

Choose PDF number:

------------------------------------------------------------
OUTPUT FILES
------------------------------------------------------------

Generated files:

output/transactions.json

output/transactions.csv

extracted/statement.txt

------------------------------------------------------------
JSON OUTPUT EXAMPLE
------------------------------------------------------------

[
  {
    "date": "01/04/2026",
    "description": "Amazon Purchase",
    "amount": -49.99
  },
  {
    "date": "05/04/2026",
    "description": "Salary",
    "amount": 2500.00
  }
]

------------------------------------------------------------
CSV OUTPUT EXAMPLE
------------------------------------------------------------

date,description,amount
01/04/2026,Amazon Purchase,-49.99
05/04/2026,Salary,2500.00

------------------------------------------------------------
HOW IT WORKS
------------------------------------------------------------

PDF
 ↓
Text Extraction
 ↓
Regex Parser
 ↓
If Regex Fails
 ↓
AI Parser
 ↓
Structured Transactions
 ↓
CSV + JSON Export

------------------------------------------------------------
OCR FALLBACK SYSTEM
------------------------------------------------------------

If normal PDF extraction fails:

PDF
 ↓
OCR Extraction
 ↓
Recovered Text
 ↓
Regex Parser
 ↓
AI Parser
 ↓
Export

------------------------------------------------------------
SUPPORTED BANK TYPES
------------------------------------------------------------

Works with many formats including:

- Revolut
- Santander
- Chase
- Wise
- PayPal
- Generic bank exports
- Custom bank layouts

AI fallback significantly improves compatibility.

------------------------------------------------------------
ERROR HANDLING
------------------------------------------------------------

The application safely handles:

- Missing PDFs
- Empty folders
- Corrupted PDFs
- OCR failures
- AI failures
- Invalid JSON
- Empty transactions
- Unsupported formats

------------------------------------------------------------
SECURITY NOTES
------------------------------------------------------------

IMPORTANT:

Never upload real API keys or private bank statements to GitHub.

Add this to .gitignore:

uploads/
output/
extracted/
.env

------------------------------------------------------------
FUTURE IMPROVEMENTS
------------------------------------------------------------

BACKEND

- FastAPI API
- Django integration
- PostgreSQL support
- Async workers
- Authentication system

------------------------------------------------------------

AI FEATURES

- Fraud detection
- Subscription detection
- Spending categorization
- AI financial summaries
- Monthly analytics
- AI assistant chatbot

------------------------------------------------------------

FRONTEND

- React dashboard
- Drag-and-drop uploads
- Analytics charts
- Transaction search
- User accounts

------------------------------------------------------------
EXAMPLE FUTURE AI QUERIES
------------------------------------------------------------

"How much did I spend on food?"

"Find suspicious transactions."

"Show monthly subscriptions."

"Generate a spending report."

"Compare April vs May spending."

------------------------------------------------------------
TROUBLESHOOTING
------------------------------------------------------------

NO PDF FILES FOUND

Error:

No PDF files found in uploads/

Fix:

Add PDFs inside:

uploads/

------------------------------------------------------------

OCR NOT WORKING

Install:

sudo dnf install tesseract

sudo dnf install poppler-utils

------------------------------------------------------------

OPENAI ERRORS

Check:
- API key
- Internet connection
- OpenAI account credits

------------------------------------------------------------

NO TRANSACTIONS FOUND

Possible reasons:
- Unsupported format
- OCR failure
- Corrupted PDF
- Unusual layout

Try:
- Better PDF quality
- AI parsing
- OCR support



# License

## Non-Commercial License

This project is provided for personal, educational, and non-commercial use only.

You are NOT allowed to:

- Sell this software
- Use this software in commercial products
- Monetize content generated directly with this software
- Redistribute modified versions for commercial purposes

Commercial use requires explicit written permission from the author.

---

# Disclaimer

This software is provided "as is", without warranty of any kind.
The author is not responsible for any damages or misuse resulting from the use of this software.


------------------------------------------------------------
AUTHOR
------------------------------------------------------------

GitHub:
https://github.com/okbuo
