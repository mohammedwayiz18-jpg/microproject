
import pandas as pd
from pathlib import Path

DATA_FILE = Path("data/transactions.csv")

COLUMNS = [
    "date", "type", "category", "amount", "description"
]


def initialize_database():
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)

    if not DATA_FILE.exists():
        pd.DataFrame(columns=COLUMNS).to_csv(
            DATA_FILE, index=False
        )


def load_transactions():
    initialize_database()
    df = pd.read_csv(DATA_FILE)

    if not df.empty:
        df["date"] = pd.to_datetime(
            df["date"], errors="coerce"
        )
        df["amount"] = pd.to_numeric(
            df["amount"], errors="coerce"
        ).fillna(0)

    return df


def add_transaction(transaction):
    df = load_transactions()

    new_record = pd.DataFrame([transaction])
    new_record["date"] = pd.to_datetime(new_record["date"])

    df = pd.concat([df, new_record], ignore_index=True)
    df.to_csv(DATA_FILE, index=False)
