# %% [markdown]
# # Late returns by film category
# 
# An exploration notebook: which film categories are most often returned late?
# 
# In the workshop you run it in VS Code, then turn it into a script.

# %%
import os
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import URL, create_engine, text


import psycopg

load_dotenv()  # finds .env and copies each NAME=value line into os.environ

url = URL.create(
    "postgresql+psycopg",
    username=os.environ["PGUSER"],
    password=os.environ["PGPASSWORD"],
    host=os.environ["PGHOST"],
    port=int(os.environ["PGPORT"]),
    database=os.environ["PGDATABASE"],
)
engine = create_engine(url)

query = text("""
    SELECT c.name AS category,
           COUNT(*) AS rentals,
           COUNT(*) FILTER (
               WHERE EXTRACT(DAY FROM r.return_date - r.rental_date) > f.rental_duration
           ) AS late_returns
    FROM main.rental AS r
    JOIN main.inventory AS i ON i.inventory_id = r.inventory_id
    JOIN main.film AS f ON f.film_id = i.film_id
    JOIN main.film_category AS fc ON fc.film_id = f.film_id
    JOIN main.category AS c ON c.category_id = fc.category_id
    WHERE r.return_date IS NOT NULL
    GROUP BY c.name
""")

with engine.connect() as conn:
    late = pd.read_sql(query, conn)

late.head()

late["late_pct"] = (100 * late["late_returns"] / late["rentals"]).round(1)
late = late.sort_values("late_pct", ascending=False)
late

Path("output").mkdir(exist_ok=True)
late.to_csv("output/late_returns_by_category.csv", index=False)
print("Saved", len(late), "categories")


