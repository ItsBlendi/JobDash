from flask import Blueprint, render_template, request
from flask_login import login_required, current_user
from models.job import Job
from database import get_db

jobs_bp = Blueprint('jobs', __name__)

def save_search_history(keyword, location, category):
    if not any([keyword, location, category]):
        return
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) as count FROM search_history WHERE user_id = ?", (current_user.id,))
    count = cursor.fetchone()['count']
    if count >= 10:
        cursor.execute("""
            DELETE FROM search_history WHERE id = (
                SELECT id FROM search_history WHERE user_id = ? ORDER BY searched_at ASC LIMIT 1
            )
        """, (current_user.id,))
    cursor.execute("""
        INSERT INTO search_history (user_id, keyword, location, category)
        VALUES (?, ?, ?, ?)
    """, (current_user.id, keyword, location, category))
    conn.commit()
    conn.close()

@jobs_bp.route('/jobs')
@login_required
def index():
    keyword = request.args.get('keyword')
    location = request.args.get('location')
    category = request.args.get('category')
    job_type = request.args.get('job_type')

    if keyword or location or category:
        save_search_history(keyword, location, category)

    all_jobs = Job.search(keyword=keyword, location=location, category=category)

    # Filter by job type in Python after fetching
    if job_type:
        all_jobs = [j for j in all_jobs if j.job_type and job_type.lower() in j.job_type.lower()]

    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT job_id FROM saved_jobs WHERE user_id = ?", (current_user.id,))
    saved_job_ids = {row['job_id'] for row in cursor.fetchall()}

    cursor.execute("""
        SELECT * FROM search_history WHERE user_id = ?
        ORDER BY searched_at DESC LIMIT 5
    """, (current_user.id,))
    recent_searches = cursor.fetchall()
    conn.close()

    categories = Job.get_categories()

    return render_template('jobs/index.html',
                           jobs=all_jobs,
                           categories=categories,
                           saved_job_ids=saved_job_ids,
                           recent_searches=recent_searches,
                           search_values={
                               'keyword': keyword,
                               'location': location,
                               'category': category,
                               'job_type': job_type
                           })