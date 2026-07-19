import sqlite3
from importlib.resources import files
from pathlib import Path

def connect(database):
    path = Path(database)
    path.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(path)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection

def initialise_database(connection):
    schema = files("sales_analytics.sql").joinpath("schema.sql").read_text(encoding="utf-8")
    connection.executescript(schema)
    connection.commit()
