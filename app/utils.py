def normalize_amount(amount):

    amount = amount.replace(",", "")
    amount = amount.replace("€", "")
    amount = amount.replace("$", "")

    return float(amount)
