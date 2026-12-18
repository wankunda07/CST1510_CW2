import sqlite3
import pandas as pd


def create_records_table(conn):
    conn.execute("""
       CREATE TABLE IF NOT EXISTS records (
           id INTEGER PRIMARY KEY AUTOINCREMENT,
           title TEXT,
           data TEXT
        )
    """)
    conn.commit()


def load_csv(conn, csv_path):
    df = pd.read_csv(csv_path)

    for _, row in df.iterrows():
        title = str(row.iloc[0])
        data = row.to_json()

        conn.execute(
            "INSERT INTO records (title, data) VALUES (?, ?)",
            (title, data)
        )

    conn.commit()
    return len(df)


def count_records(conn):
    return conn.execute(
        "SELECT COUNT(*) FROM records"
    ).fetchone()[0]


def get_columns(conn):
    return ["id", "title", "data"]


def get_all_records(conn):
    return pd.read_sql_query(
        "SELECT * FROM records", conn
    )


def search_records(conn, search_term):
    return pd.read_sql_query(
        "SELECT * FROM records WHERE title LIKE ?",
        conn,
        params=(f"%{search_term}%",)
    )


def add_record(conn, record):
    conn.execute(
        "INSERT INTO records (title, data) VALUES (?, ?)",
        (record["title"], record["data"])
    )
    conn.commit()


def update_record(conn, record_id, title, data):
    conn.execute(
        "UPDATE records SET title = ?, data = ? WHERE id = ?",
        (title, data, record_id)
    )
    conn.commit()
def delete_record(conn, record_id):
    conn.execute(
        "DELETE FROM records WHERE id = ?",
        (record_id,)
    )
    conn.commit()