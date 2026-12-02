"""Local file and SQLite exercise; this is not a cloud storage service."""

import sqlite3
from pathlib import Path


def main() -> None:
    data_dir = Path("lab-data")
    data_dir.mkdir(exist_ok=True)
    sample = data_dir / "sample.txt"
    sample.write_text("Hello from the local storage practical.\n", encoding="utf-8")

    with sqlite3.connect("lab.db") as database:
        database.execute(
            "CREATE TABLE IF NOT EXISTS objects "
            "(name TEXT PRIMARY KEY, content TEXT NOT NULL)"
        )
        database.execute(
            "INSERT OR REPLACE INTO objects (name, content) VALUES (?, ?)",
            (sample.name, sample.read_text(encoding="utf-8")),
        )
        rows = database.execute("SELECT name, content FROM objects").fetchall()

    print("Local file:", sample.resolve())
    print("SQLite rows:")
    for name, content in rows:
        print(f"- {name}: {content.strip()}")
    print("This local demo is not a managed cloud storage/database service.")


if __name__ == "__main__":
    main()
