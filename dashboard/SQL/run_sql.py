from pathlib import Path

import duckdb


project_dir = Path(__file__).resolve().parent
sql_dir = project_dir / "sql"
sql_files = sorted(sql_dir.glob("[0-9][0-9]_*.sql"))

if not sql_files:
    raise FileNotFoundError(f"No numbered SQL scripts found in {sql_dir}")

con = duckdb.connect(str(project_dir / "harvestiq.duckdb"))
try:
    for sql_file in sql_files:
        con.execute(sql_file.read_text(encoding="utf-8"))
        print(f"Executed successfully: {sql_file.name}")

    print("All available SQL operations completed!")
finally:
    con.close()