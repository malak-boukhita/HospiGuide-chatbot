import os
from pathlib import Path

import psycopg
from dotenv import load_dotenv
from psycopg.rows import dict_row

load_dotenv(Path(__file__).resolve().with_name(".env"))


def get_db_connection(*, user=None, password=None):
    return psycopg.connect(
        host=os.getenv("HOSPIGUIDE_DB_HOST", "127.0.0.1"),
        port=int(os.getenv("HOSPIGUIDE_DB_PORT", "5432")),
        dbname=os.getenv("HOSPIGUIDE_DB_NAME", "hospiguide"),
        user=user or os.getenv("HOSPIGUIDE_DB_USER", "hospiguide_app"),
        password=password if password is not None else os.getenv("HOSPIGUIDE_DB_PASSWORD", ""),
        connect_timeout=5,
        row_factory=dict_row,
    )