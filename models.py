import sqlite3
import os

DATABASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'designboom.db')


def get_db():
    """Get database connection."""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db():
    """Initialize the database schema."""
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS categories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            slug TEXT NOT NULL UNIQUE,
            description TEXT
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS articles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            slug TEXT NOT NULL,
            category TEXT NOT NULL,
            content TEXT,
            excerpt TEXT,
            image_url TEXT,
            author TEXT DEFAULT 'designboom team',
            connections INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            is_featured INTEGER DEFAULT 0,
            is_editors_pick INTEGER DEFAULT 0
        )
    ''')

    conn.commit()
    conn.close()


def is_db_empty():
    """Check if the database has any articles."""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM articles")
    count = cursor.fetchone()[0]
    conn.close()
    return count == 0


def get_articles(category=None, limit=None, offset=0, featured_only=False, editors_pick=False):
    """Get articles with optional filtering."""
    conn = get_db()
    cursor = conn.cursor()

    query = "SELECT * FROM articles WHERE 1=1"
    params = []

    if category:
        query += " AND category = ?"
        params.append(category)

    if featured_only:
        query += " AND is_featured = 1"

    if editors_pick:
        query += " AND is_editors_pick = 1"

    query += " ORDER BY created_at DESC"

    if limit:
        query += " LIMIT ? OFFSET ?"
        params.extend([limit, offset])

    cursor.execute(query, params)
    articles = cursor.fetchall()
    conn.close()
    return articles


def get_article_by_slug(slug):
    """Get a single article by slug."""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM articles WHERE slug = ?", (slug,))
    article = cursor.fetchone()
    conn.close()
    return article


def search_articles(query):
    """Search articles by title and content."""
    conn = get_db()
    cursor = conn.cursor()
    search_term = f"%{query}%"
    cursor.execute(
        "SELECT * FROM articles WHERE title LIKE ? OR content LIKE ? ORDER BY created_at DESC",
        (search_term, search_term)
    )
    articles = cursor.fetchall()
    conn.close()
    return articles


def get_categories():
    """Get all categories."""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM categories ORDER BY name")
    categories = cursor.fetchall()
    conn.close()
    return categories


def get_category_by_slug(slug):
    """Get a category by slug."""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM categories WHERE slug = ?", (slug,))
    category = cursor.fetchone()
    conn.close()
    return category


def count_articles(category=None):
    """Count articles, optionally by category."""
    conn = get_db()
    cursor = conn.cursor()
    if category:
        cursor.execute("SELECT COUNT(*) FROM articles WHERE category = ?", (category,))
    else:
        cursor.execute("SELECT COUNT(*) FROM articles")
    count = cursor.fetchone()[0]
    conn.close()
    return count


def create_article(data):
    """Create a new article."""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO articles (title, slug, category, content, excerpt, image_url, author, connections, created_at, is_featured, is_editors_pick)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (
        data.get('title'),
        data.get('slug'),
        data.get('category'),
        data.get('content', ''),
        data.get('excerpt', ''),
        data.get('image_url', ''),
        data.get('author', 'designboom team'),
        data.get('connections', 0),
        data.get('created_at'),
        data.get('is_featured', 0),
        data.get('is_editors_pick', 0)
    ))
    conn.commit()
    article_id = cursor.lastrowid
    conn.close()
    return article_id


def reset_db():
    """Reset the database by dropping all tables and reinitializing."""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("DROP TABLE IF EXISTS articles")
    cursor.execute("DROP TABLE IF EXISTS categories")
    conn.commit()
    conn.close()
    init_db()


def get_related_articles(category, exclude_slug, limit=3):
    """Get related articles from the same category."""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM articles WHERE category = ? AND slug != ? ORDER BY created_at DESC LIMIT ?",
        (category, exclude_slug, limit)
    )
    articles = cursor.fetchall()
    conn.close()
    return articles
