import os

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine

load_dotenv()

user = os.environ.get("USER")
password = os.environ.get("PASSWORD")
host = os.environ.get("HOST")
port = os.environ.get("PORT")
database = os.environ.get("DATABASE")

spreadsheet = "./sources/hotel_revenue_historical_full-2.xlsx"

initial_year = 2018
final_year = 2020


def format_column_names(df: pd.DataFrame):
    df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]


def load_spredsheet() -> dict[str, pd.DataFrame]:
    dfs: dict[str, pd.DataFrame] = dict()

    sheets = [
        *{str(year) for year in range(initial_year, final_year + 1)},
        "meal_cost",
        "market_segment",
    ]

    for sheet in sheets:
        print(f"# {sheet}\n")

        df = pd.read_excel(spreadsheet, sheet_name=sheet)
        format_column_names(df)

        print(df.head(5))

        dfs[sheet] = df

    return dfs


def main():
    print("Hello from hotel-data-projecto!")

    engine = create_engine(
        f"mysql+pymysql://{user}:{password}@{host}:{port}/{database}"
    )

    print("# LOADING SPREADSHEET #")
    dfs = load_spredsheet()

    print("# SAVING TO DATABASE #")
    for name, df in dfs.items():
        print(f"# Saving { name } to { database } database\n")
        df.to_sql(name, engine, if_exists="replace")


if __name__ == "__main__":
    main()
