import sqlite3
from typing import List, Optional, Dict
from .types import MediaType, UnifiedMetadata

class DatabaseManager:
    def __init__(self, db_path: str = "media_catalog.db"):
        self.db_path = db_path
        self.init_db()

    def get_connection(self):
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def init_db(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS Media (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            type TEXT,
            title TEXT,
            author_artist TEXT,
            domain TEXT,
            subgenre TEXT,
            year INTEGER,
            format TEXT,
            path TEXT UNIQUE,
            cover_url TEXT,
            source TEXT,
            confidence REAL
        )
        ''')
        conn.commit()
        conn.close()

    def add_media_item(self, media_type: MediaType, metadata: UnifiedMetadata, fmt: str, path: str):
        conn = self.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute('''
                INSERT INTO Media(type, title, author_artist, domain, subgenre, year, format, path, cover_url, source, confidence)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(path) DO UPDATE SET
                    type=excluded.type,
                    title=excluded.title,
                    author_artist=excluded.author_artist,
                    domain=excluded.domain,
                    subgenre=excluded.subgenre,
                    year=excluded.year,
                    format=excluded.format,
                    cover_url=excluded.cover_url,
                    source=excluded.source,
                    confidence=excluded.confidence
            ''', (
                media_type.value,
                metadata.title,
                metadata.author_artist,
                metadata.domain,
                metadata.subgenre,
                metadata.year,
                fmt,
                path,
                metadata.cover_url,
                metadata.source,
                metadata.confidence
            ))
            conn.commit()
        except Exception as e:
            print(f"Error adding to DB: {e}")
        finally:
            conn.close()

    def search_media(self, query: str) -> List[Dict]:
        conn = self.get_connection()
        cursor = conn.cursor()
        q_param = f"%{query}%"
        cursor.execute("SELECT * FROM Media WHERE title LIKE ? OR author_artist LIKE ?", (q_param, q_param))
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]

    def get_all_media(self, media_type: Optional[str] = None, domain: Optional[str] = None, subgenre: Optional[str] = None) -> List[Dict]:
        conn = self.get_connection()
        cursor = conn.cursor()
        sql = "SELECT * FROM Media WHERE 1=1"
        params = []
        if media_type:
            sql += " AND type=?"
            params.append(media_type)
        if domain:
            sql += " AND domain=?"
            params.append(domain)
        if subgenre:
            sql += " AND subgenre=?"
            params.append(subgenre)
        
        cursor.execute(sql, params)
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]
