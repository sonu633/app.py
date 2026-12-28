from pathlib import Path

import duckdb
import pandas as pd

DB_PATH = Path(__file__).with_name("market_data.duckdb")

def save_data(df: pd.DataFrame) -> None:
    with duckdb.connect(str(DB_PATH)) as con:
        con.register("validated_data", df)
        con.execute(
            "CREATE OR REPLACE TABLE market_prices AS "
            "SELECT * FROM validated_data"
        )

def read_data() -> pd.DataFrame:
    with duckdb.connect(str(DB_PATH), read_only=True) as con:
        return con.execute("SELECT * FROM market_prices").df()