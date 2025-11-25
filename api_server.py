from flask import Flask, jsonify, request
from flask_cors import CORS
import sqlite3
from contextlib import contextmanager

app = Flask(__name__)
CORS(app)  # Enable CORS for frontend access

DATABASE = 'jobs.db'

@contextmanager
def get_db():
    """Context manager for database connections"""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row  # Return rows as dictionaries
    try:
        yield conn
    finally:
        conn.close()

def row_to_dict(row):
    """Convert SQLite Row to dictionary"""
    return {
        'id': row['id'],
        'company': row['company'],
        'title': row['title'],
        'category': row['category'],
        'location': row['location'],
        'locationType': row['location_type'],
        'region': row['region'],
        'description': row['description'],
        'salary': row['salary'],
        'url': row['url'],
        'techStack': row['tech_stack']
    }

@app.route('/api/jobs', methods=['GET'])
def get_jobs():
    """
    Get all jobs with optional filtering
    Query parameters:
    - category: Filter by job category (design, product, data, marketing, sales, operations)
    - region: Filter by region (global, us, europe, africa)
    - location_type: Filter by location type (remote, hybrid, onsite)
    """
    category = request.args.get('category')
    region = request.args.get('region')
    location_type = request.args.get('location_type')

    query = "SELECT * FROM jobs WHERE 1=1"
    params = []

    if category:
        query += " AND category = ?"
        params.append(category)

    if region:
        query += " AND region = ?"
        params.append(region)

    if location_type:
        query += " AND location_type = ?"
        params.append(location_type)

    query += " ORDER BY created_at DESC"

    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute(query, params)
        rows = cursor.fetchall()
        jobs = [row_to_dict(row) for row in rows]

    return jsonify(jobs)

@app.route('/api/jobs/<int:job_id>', methods=['GET'])
def get_job(job_id):
    """Get a specific job by ID"""
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM jobs WHERE id = ?", (job_id,))
        row = cursor.fetchone()

    if row is None:
        return jsonify({'error': 'Job not found'}), 404

    return jsonify(row_to_dict(row))

@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Get statistics about jobs in the database"""
    with get_db() as conn:
        cursor = conn.cursor()

        # Total jobs
        cursor.execute("SELECT COUNT(*) as total FROM jobs")
        total = cursor.fetchone()['total']

        # Jobs by category
        cursor.execute("""
            SELECT category, COUNT(*) as count
            FROM jobs
            GROUP BY category
            ORDER BY count DESC
        """)
        by_category = [dict(row) for row in cursor.fetchall()]

        # Jobs by region
        cursor.execute("""
            SELECT region, COUNT(*) as count
            FROM jobs
            GROUP BY region
            ORDER BY count DESC
        """)
        by_region = [dict(row) for row in cursor.fetchall()]

        # Jobs by location type
        cursor.execute("""
            SELECT location_type, COUNT(*) as count
            FROM jobs
            GROUP BY location_type
            ORDER BY count DESC
        """)
        by_location_type = [dict(row) for row in cursor.fetchall()]

    return jsonify({
        'total': total,
        'by_category': by_category,
        'by_region': by_region,
        'by_location_type': by_location_type
    })

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'message': 'API is running'})

@app.route('/')
def index():
    """API information endpoint"""
    return jsonify({
        'name': 'Design & Go-to-Market Job Board API',
        'version': '1.0.0',
        'endpoints': {
            '/api/jobs': 'Get all jobs (supports filtering)',
            '/api/jobs/<id>': 'Get specific job by ID',
            '/api/stats': 'Get job statistics',
            '/api/health': 'Health check'
        }
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
