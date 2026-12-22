import json 
from pathlib import Path 

BOOK_FILE = Path(__file__).resolve().parent / "book.json"

def load_book():
    if not BOOK_FILE.exists():
        return [] 
    content = BOOK_FILE.read_text(encoding= "utf-8").strip()
    if not content:
        return []

    return json.loads(content)


def save_book(contacts):
    BOOK_FILE.write_text(
        json.dumps(contacts, indent = 2, ensure_ascii=False),
        encoding = "utf-8", 
    )
