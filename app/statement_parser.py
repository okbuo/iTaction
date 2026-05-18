import re

def parse_statement_regex(text):

    transactions = []

    patterns = [

        r"(\d{2}/\d{2}/\d{4})\s+(.*?)\s+(-?\d+\.\d{2})",

        r"(\d{2}-\d{2}-\d{4})\s+(.*?)\s+(-?\d+\.\d{2})",

        r"(\d{4}/\d{2}/\d{2})\s+(.*?)\s+(-?\d+\.\d{2})"
    ]

    lines = text.split("\n")

    for line in lines:

        line = line.strip()

        if not line:
            continue

        for pattern in patterns:

            match = re.search(pattern, line)

            if match:

                try:

                    transaction = {
                        "date": match.group(1),
                        "description": match.group(2).strip(),
                        "amount": float(match.group(3))
                    }

                    transactions.append(transaction)

                    break

                except Exception:
                    continue

    return transactions
