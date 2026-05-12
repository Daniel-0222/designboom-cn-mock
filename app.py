"""
designboom.cn mock website - Flask application
A mock of the designboom architecture & design magazine.
"""

import math
import json
from flask import Flask, render_template, request, jsonify, abort
from models import (init_db, is_db_empty, get_articles, get_article_by_slug,
                    search_articles, get_categories, get_category_by_slug,
                    count_articles, get_related_articles, create_article, reset_db)
from seed_data import seed_database

app = Flask(__name__)
app.config['SECRET_KEY'] = 'designboom-mock-secret-key'

ARTICLES_PER_PAGE = 12
VALID_CATEGORIES = ['architecture', 'art', 'design', 'technology', 'interiors', 'urban-environment']


@app.before_request
def setup_database():
    """Initialize and seed database on first request."""
    if not hasattr(app, '_db_initialized'):
        init_db()
        if is_db_empty():
            seed_database()
        app._db_initialized = True


@app.context_processor
def inject_categories():
    """Make categories available to all templates."""
    categories = get_categories()
    return dict(nav_categories=categories)


@app.route('/')
def index():
    """Homepage with featured articles and latest articles."""
    featured = get_articles(featured_only=True, limit=5)
    editors_picks = get_articles(editors_pick=True, limit=4)
    latest = get_articles(limit=12)
    return render_template('index.html',
                           featured=featured,
                           editors_picks=editors_picks,
                           latest=latest)


@app.route('/<slug>/')
def category_or_page(slug):
    """Category archive page - matches designboom URL pattern like /architecture/"""
    cat = get_category_by_slug(slug)
    if not cat:
        abort(404)

    page = request.args.get('page', 1, type=int)
    total = count_articles(category=slug)
    total_pages = max(1, math.ceil(total / ARTICLES_PER_PAGE))
    offset = (page - 1) * ARTICLES_PER_PAGE
    articles = get_articles(category=slug, limit=ARTICLES_PER_PAGE, offset=offset)

    return render_template('category.html',
                           category=cat,
                           articles=articles,
                           page=page,
                           total_pages=total_pages,
                           total=total)


@app.route('/<category>/<slug>/')
def article_detail(category, slug):
    """Single article detail page - matches designboom URL /architecture/article-slug/"""
    cat = get_category_by_slug(category)
    if not cat:
        abort(404)

    art = get_article_by_slug(slug)
    if not art:
        abort(404)

    related = get_related_articles(art['category'], slug, limit=3)
    return render_template('article.html', article=art, related=related)


@app.route('/search-result/')
def search():
    """Search results page - matches designboom URL /search-result/?q="""
    query = request.args.get('q', '').strip()
    results = []
    if query:
        results = search_articles(query)
    return render_template('search.html', query=query, results=results)


# ============================================
# ENV-SUPPORT ROUTES (hidden, for testing)
# ============================================

@app.route('/env/reset')
def env_reset():
    """Reset database to seed state."""
    reset_db()
    seed_database()
    return jsonify({'status': 'ok', 'message': 'Database reset to seed state'})


@app.route('/env/state')
def env_state():
    """Return current state as JSON."""
    articles = get_articles()
    categories = get_categories()
    return jsonify({
        'status': 'ok',
        'total_articles': len(articles),
        'total_categories': len(categories),
        'articles': [dict(a) for a in articles],
        'categories': [dict(c) for c in categories]
    })


@app.route('/env/articles', methods=['POST'])
def env_create_article():
    """Create a new article."""
    data = request.get_json()
    if not data:
        return jsonify({'status': 'error', 'message': 'No JSON data provided'}), 400

    required_fields = ['title', 'slug', 'category']
    for field in required_fields:
        if field not in data:
            return jsonify({'status': 'error', 'message': f'Missing field: {field}'}), 400

    article_id = create_article(data)
    return jsonify({'status': 'ok', 'article_id': article_id}), 201


@app.errorhandler(404)
def page_not_found(e):
    """Custom 404 page."""
    return render_template('404.html'), 404


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
