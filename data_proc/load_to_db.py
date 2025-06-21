import sqlite3
import pandas as pd
conn = sqlite3.connect('data_proc/life_twin.db')
for name, path in [
    ('wearables', 'data_proc/clean_sleep.csv'),
    ('finance',   'data_proc/clean_finance.csv'),
    ('calendar',  'data_proc/clean_calendar.csv')
]:
    df = pd.read_csv(path)
    df.to_sql(name, conn, if_exists='replace', index=False)
conn.close()
print("Data loaded to SQLite")
