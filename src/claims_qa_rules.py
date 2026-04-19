import pandas as pd


def run_qa(path: str = "data/claims_sample.csv") -> dict:
    df = pd.read_csv(path)
    return {
        "rows": len(df),
        "duplicate_patients": int(df["patient_id"].duplicated().sum()),
        "negative_days_supply": int((df["days_supply"] < 0).sum()),
    }


if __name__ == "__main__":
    result = run_qa()
    print(result)
