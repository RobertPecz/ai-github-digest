"""Track repositories included in confirmed Gmail deliveries."""
import sqlite3

from .models import Repository


def repository_key(repo: Repository) -> str:
    return f"github:{repo['id']}" if "id" in repo else repo["url"].lower()


def prepare_history(db: sqlite3.Connection) -> set[str]:
    db.execute("CREATE TABLE IF NOT EXISTS delivered (repo_key TEXT PRIMARY KEY)")
    return {row[0] for row in db.execute("SELECT repo_key FROM delivered")}


def record_delivery(db: sqlite3.Connection, repos: list[Repository]) -> None:
    with db:
        db.executemany("INSERT INTO delivered VALUES (?)", [(repository_key(r),) for r in repos])
