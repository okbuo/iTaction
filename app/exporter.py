import json
import pandas as pd

def export_to_json(transactions):

    with open(
        "output/transactions.json",
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            transactions,
            f,
            indent=4
        )

def export_to_csv(transactions):

    df = pd.DataFrame(transactions)

    df.to_csv(
        "output/transactions.csv",
        index=False
    )
