import bz2
import mwxml
import mwparserfromhell
import sqlite3

def clean_wiki_text(raw_text):
    wikicode = mwparserfromhell.parse(raw_text)
    return wikicode.strip_code()

def dump_to_sqlite(dump_path, db_path, limit):
    conn = sqlite3.connect(db_path)
    c = conn.cursor()
    conn.execute("""
                 CREATE TABLE IF NOT EXISTS documents (
                     doc_id INTEGER PRIMARY KEY AUTOINCREMENT,
                     title TEXT,
                     text TEXT
                 )
                 """)
    

    dump = mwxml.Dump.from_file(bz2.open(dump_path, "rb"))
    count = 0

    for page in dump.pages:
        if page.redirect or page.namespace != 0:
            continue

        revision = next(page, None)
        if revision is None or revision.text is None:
            continue

        clean_text = clean_wiki_text(revision.text)
        if len(clean_text) < 200:
            continue

        conn.execute(
            "INSERT INTO documents (doc_id, title, text) VALUES (?, ?, ?)",
            (page.id, page.title, clean_text)
        )
        count += 1

        if count % 1000 == 0:
            print(f"Loaded {count} documents...")
            conn.commit()

        if limit and count >= limit:
            break

    conn.commit()
    conn.close()
    print(f"Done. {count} documents loaded into {db_path}")


if __name__ == "__main__":
    dump_to_sqlite(
        "simplewiki-latest-pages-articles-multistream.xml.bz2",
        "wiki_corpus.db",
        limit=2000
    )
    