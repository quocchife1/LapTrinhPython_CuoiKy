#!/usr/bin/env python3
"""Example analysis script.

Tries to connect to Postgres (Gold layer) using .env or default creds; if connection fails,
falls back to reading `data/linkedin_23/postings.csv` and runs simple aggregated analyses,
then writes simple PNG charts into `examples/output/`.

This script does NOT modify ETL code — it only reads outputs or local CSVs.
"""
import os
import sys
from pathlib import Path

try:
    import pandas as pd
    import matplotlib.pyplot as plt
except Exception:
    print("This script requires pandas and matplotlib. Install via dev_requirements.txt or pip.")
    sys.exit(1)

try:
    from dotenv import load_dotenv
except Exception:
    def load_dotenv():
        return

load_dotenv()


OUTPUT_DIR = Path(__file__).parent / 'output'
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def read_csv_fallback():
    csv_path = Path('data') / 'linkedin_23' / 'postings.csv'
    if csv_path.exists():
        print(f"Reading local CSV: {csv_path}")
        return pd.read_csv(csv_path, low_memory=False)
    else:
        raise FileNotFoundError(f"CSV not found at {csv_path}.")


def simple_plots(df: pd.DataFrame):
    # Top companies by postings
    if 'company_id' in df.columns:
        top_comp = df['company_id'].value_counts().head(10)
        plt.figure(figsize=(8,5))
        top_comp.plot(kind='bar')
        plt.title('Top 10 Companies by Posting Count')
        plt.tight_layout()
        p = OUTPUT_DIR / 'top_companies.png'
        plt.savefig(p)
        plt.close()
        print(f"Wrote {p}")

    # Pay period distribution
    if 'pay_period' in df.columns:
        pay = df['pay_period'].fillna('unknown').value_counts()
        plt.figure(figsize=(6,4))
        pay.plot(kind='bar')
        plt.title('Pay Period Distribution')
        plt.tight_layout()
        p = OUTPUT_DIR / 'pay_period_dist.png'
        plt.savefig(p)
        plt.close()
        print(f"Wrote {p}")

    # Title word cloud-like top words (simple)
    if 'title' in df.columns:
        titles = df['title'].dropna().astype(str)
        words = titles.str.cat(sep=' ').lower().split()
        s = pd.Series(words)
        common = s.value_counts().head(20)
        plt.figure(figsize=(8,4))
        common.plot(kind='bar')
        plt.title('Top words in job titles (naive)')
        plt.tight_layout()
        p = OUTPUT_DIR / 'title_top_words.png'
        plt.savefig(p)
        plt.close()
        print(f"Wrote {p}")


def main():
    # Attempt DB connection -- optional
    tried_db = False
    df = None

    # Minimal DB attempt: use psycopg2 if available and credentials from environment
    try:
        import psycopg2
        from psycopg2.extras import RealDictCursor
        tried_db = True
        pg_host = os.getenv('POSTGRES_HOST', 'localhost')
        pg_port = int(os.getenv('POSTGRES_PORT', os.getenv('POSTGRES_PORT', '5433')))
        pg_db = os.getenv('POSTGRES_DB', 'postgres')
        pg_user = os.getenv('POSTGRES_USER', 'admin')
        pg_pass = os.getenv('POSTGRES_PASSWORD', 'admin123')
        print(f"Attempting Postgres connection to {pg_host}:{pg_port} (db={pg_db})")
        conn = psycopg2.connect(host=pg_host, port=pg_port, dbname=pg_db, user=pg_user, password=pg_pass, connect_timeout=5)
        cur = conn.cursor(cursor_factory=RealDictCursor)
        # Try a safe query on a likely table
        cur.execute("SELECT table_name FROM information_schema.tables WHERE table_schema='public' LIMIT 1;")
        rows = cur.fetchall()
        print("Postgres reachable; reading limited sample from a postings table if present...")
        # try common table names
        for tbl in ['job_postings', 'postings', 'job_postings_2023', 'job_postings_csv']:
            try:
                cur.execute(f"SELECT * FROM {tbl} LIMIT 1000;")
                sample = cur.fetchall()
                if sample:
                    df = pd.DataFrame(sample)
                    break
            except Exception:
                continue
        cur.close()
        conn.close()
    except Exception:
        if tried_db:
            print('Postgres attempted but not accessible (falling back to CSV).')

    if df is None:
        try:
            df = read_csv_fallback()
        except Exception as e:
            print('Unable to load data from DB or CSV:', e)
            sys.exit(1)

    simple_plots(df)


if __name__ == '__main__':
    main()
