from flask import Blueprint, render_template, redirect, url_for, flash, request, session
from flask_login import login_required, current_user
from models.saved_job import SavedJob

saved_bp = Blueprint('saved', __name__)

@saved_bp.route('/saved')
@login_required
def index():
    # Store the current count as "seen" in the session
    saved_list = SavedJob.get_by_user(current_user.id)
    session['seen_saved_count'] = len(saved_list)
    return render_template('saved/index.html', saved_jobs=saved_list)

@saved_bp.route('/saved/add/<int:job_id>', methods=['POST'])
@login_required
def add(job_id):
    SavedJob.save(current_user.id, job_id)
    return redirect(request.referrer or url_for('jobs.index'))

@saved_bp.route('/saved/remove/<int:job_id>', methods=['POST'])
@login_required
def remove(job_id):
    SavedJob.unsave(current_user.id, job_id)
    session['seen_saved_count'] = session.get('seen_saved_count', 1) - 1
    return redirect(request.referrer or url_for('saved.index'))

@saved_bp.route('/saved/update_status/<int:job_id>', methods=['POST'])
@login_required
def update_status(job_id):
    new_status = request.form.get('status')
    if SavedJob.update_status(current_user.id, job_id, new_status):
        flash(f'Status updated to {new_status}!', 'success')
    return redirect(url_for('saved.index'))