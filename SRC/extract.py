import pandas as pd

def extract():
    df = pd.read_excel("../Data/Superstore.xls")

    df["Order Date"] = pd.to_datetime(df["Order Date"])

    return df