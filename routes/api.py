from flask import Blueprint, jsonify, request
from models.job import Job
from database import get_db

api_bp = Blueprint('api', __name__, url_prefix='/api')

@api_bp.route('/jobs', methods=['GET'])
def get_jobs():
    """Returns job listings as JSON data"""
    # Allow users to limit results via URL (e.g., /api/jobs?limit=5)
    limit = request.args.get('limit', 20, type=int)
    
    all_jobs = Job.get_all(limit=limit)
    
    # Convert Job objects to dictionaries for JSON serialization
    job_list = []
    for job in all_jobs:
        job_list.append({
            'id': job.id,
            'title': job.title,
            'company': job.company,
            'location': job.location,
            'salary': job.salary,
            'category': job.category,
            'url': job.url,
            'date_posted': job.date_posted
        })
    
    return jsonify({
        'status': 'success',
        'total_count': len(job_list),
        'data': job_list
    })

@api_bp.route('/jobs/<int:job_id>', methods=['GET'])
def get_job_detail(job_id):
    """Returns details for a single job by ID"""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM jobs WHERE id = ?", (job_id,))
    row = cursor.fetchone()
    conn.close()

    if row:
        return jsonify(dict(row))
    return jsonify({'error': 'Job not found', 'status': 404}), 404