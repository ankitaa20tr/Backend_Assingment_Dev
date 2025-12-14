# Read data from Google Sheets 
# Clean the data
# Insert the data into NeonDB
# Not crash when data is bad

import pandas as pd
import psycopg2
import gspread
import logging
from google.oauth2.service_account import Credentials
from config import DATABASE_URL, GOOGLE_SHEET_NAME

# ---------------- LOGGING ----------------
logging.basicConfig(
    filename="etl/logs/etl.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# ---------------- EXTRACT ----------------
def extract_from_sheets():
    logging.info("Starting data extraction from Google Sheets")

    scopes = [
    "https://www.googleapis.com/auth/spreadsheets", # allowed to read all spreadsheets
    "https://www.googleapis.com/auth/drive"         # allowed to check the drive
]

# load the robot’s passport from disk and attach permissions to it.
    creds = Credentials.from_service_account_file(
        "service_account.json",
        scopes=scopes
    )

    client = gspread.authorize(creds)
    sheet = client.open(GOOGLE_SHEET_NAME).sheet1
    data = sheet.get_all_records() # Each row becomes {column_name: value}

    df = pd.DataFrame(data)
    logging.info(f"Extracted {len(df)} rows") # logging how much data we got
    return df       # Extraction done


# ---------------- TRANSFORM ----------------
def transform_data(df):
    logging.info("Starting data transformation")

    # Drop rows without PassengerId
    df = df.dropna(subset=["PassengerId"])

    # Remove duplicate passengers
    df = df.drop_duplicates(subset=["PassengerId"])

    # Normalize column names
    df.columns = df.columns.str.lower()

    # Convert Survived to boolean
    df["survived"] = df["survived"].astype(bool)
    # Google Sheets uses empty strings but PostgreSQL expects NULL so, "" → crash but None → NULL → safe
    df = df.replace("", None)

    logging.info("Data transformation completed")
    return df



def load_to_db(df):
    logging.info("Starting data load into NeonDB")

    conn = psycopg2.connect(DATABASE_URL)
    conn.autocommit = True
    # Autocommita was enabled to ensure safe incremental inserts during ETL.
    cur = conn.cursor()

    # Insert embarkation first
    embarkations = {
        "S": "Southampton",
        "C": "Cherbourg",
        "Q": "Queenstown"
    }

    for code, name in embarkations.items():
        cur.execute("""
            INSERT INTO embarkation (embark_code, embark_name)
            VALUES (%s, %s)
            ON CONFLICT DO NOTHING
        """, (code, name))

    conn.commit()

    # Insert passengers 
    for _, row in df.iterrows():
        try:
            cur.execute("""
                INSERT INTO passengers (
                    passenger_id, name, sex, age,
                    survived, passenger_class, embark_code
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s)
                ON CONFLICT DO NOTHING
            """, (
                row["passengerid"],
                row["name"],
                row["sex"],
                row.get("age"),
                row["survived"],
                row["pclass"],
                row.get("embarked")
            ))
        except Exception as e:
            conn.rollback()  # reset failed trans
            logging.warning(f"Skipped row {row.get('passengerid')}: {e}")

    conn.commit()
    cur.close()
    conn.close()

    logging.info("Data load completed successfully")


def run_etl():
    df = extract_from_sheets()
    df = transform_data(df)
    load_to_db(df)
    logging.info("ETL pipeline finished")


if __name__ == "__main__":
    run_etl()
