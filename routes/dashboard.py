from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import login_required, current_user
from services.scraper import JobScraper
from services.analytics import AnalyticsService
from models.job import Job
from database import get_db

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/dashboard')
@login_required
def index():
    AnalyticsService.generate_charts()
    
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute("SELECT COUNT(DISTINCT company) as company_count FROM jobs")
    company_count = cursor.fetchone()['company_count']
    
    cursor.execute("SELECT COUNT(DISTINCT category) as cat_count FROM jobs")
    cat_count = cursor.fetchone()['cat_count']
    
    cursor.execute("SELECT COUNT(*) as saved_count FROM saved_jobs WHERE user_id = ?", (current_user.id,))
    user_saved = cursor.fetchone()['saved_count']
    
    cursor.execute("SELECT COUNT(*) as user_count FROM users")
    user_count = cursor.fetchone()['user_count']
    
    conn.close()

    stats = {
        'total_jobs': Job.count(),
        'total_companies': company_count,
        'total_categories': cat_count,
        'user_saved': user_saved,
        'user_count': user_count
    }
    
    return render_template('dashboard/index.html', stats=stats)

@dashboard_bp.route('/scrape', methods=['POST'])
@login_required
def trigger_scrape():
    scraper = JobScraper()
    count = scraper.scrape_jobs()
    if count > 0:
        AnalyticsService.generate_charts()
        flash(f'Success! Scraped {count} new jobs and updated analytics.', 'success')
    else:
        flash('Scraping finished. No new unique jobs found.', 'info')
    return redirect(url_for('dashboard.index'))