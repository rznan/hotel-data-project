import os

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, types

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


def build_dtype_map(df: pd.DataFrame) -> dict[str, types.TypeEngine]:
    bool_cols = {"is_canceled", "is_repeated_guest"}
    integer_cols = {"children"}
    dtype_map: dict[str, types.TypeEngine] = {}

    for col in df.columns:
        if col in bool_cols:
            dtype_map[col] = types.Boolean()
        elif pd.api.types.is_integer_dtype(df[col]) or col in integer_cols:
            dtype_map[col] = types.Integer()

    return dtype_map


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

        for col in ("is_canceled", "is_repeated_guest"):
            if col in df.columns:
                df[col] = df[col].astype(bool)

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
        print(f"# Saving {name} to {database} database\n")
        dtype_map = build_dtype_map(df)
        df.to_sql(name, engine, if_exists="replace", dtype=dtype_map)


if __name__ == "__main__":
    main()
