# scripts/make_sqlite.py (show in chapter)
import sqlite3, pandas as pd, pathlib
pathlib.Path("db").mkdir(exist_ok=True)
con = sqlite3.connect("db/prices.db")
pd.read_csv("data/processed/prices_with_vol.csv").to_sql("prices", con, if_exists="replace", index=False)

meta = pd.DataFrame({"ticker":["AAPL","MSFT"], "sector":["InfoTech","InfoTech"]})
meta.to_sql("meta", con, if_exists="replace", index=False)

# Simple inner join
q = """
SELECT p.ticker, p.date, p.adj_close, p.volume, m.sector
FROM prices p JOIN meta m USING(ticker)
ORDER BY date LIMIT 5;
"""
print(pd.read_sql(q, con))
con.close()