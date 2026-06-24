from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from database import get_db
from werkzeug.security import check_password_hash, generate_password_hash

profile_bp = Blueprint('profile', __name__)

@profile_bp.route('/profile')
@login_required
def index():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE id = ?", (current_user.id,))
    user = cursor.fetchone()
    conn.close()
    return render_template('profile/index.html', user=user)

@profile_bp.route('/profile/update', methods=['POST'])
@login_required
def update():
    username = request.form.get('username')
    email = request.form.get('email')
    location = request.form.get('location')
    skills = request.form.get('skills')

    conn = get_db()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            UPDATE users 
            SET username = ?, email = ?, location = ?, skills = ?
            WHERE id = ?
        """, (username, email, location, skills, current_user.id))
        conn.commit()
        flash('Profile updated successfully!', 'success')
    except Exception as e:
        flash('Error updating profile. Username or email may already be taken.', 'danger')
    finally:
        conn.close()

    return redirect(url_for('profile.index'))

@profile_bp.route('/profile/change_password', methods=['POST'])
@login_required
def change_password():
    current_password = request.form.get('current_password')
    new_password = request.form.get('new_password')
    confirm_password = request.form.get('confirm_password')

    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT password FROM users WHERE id = ?", (current_user.id,))
    user = cursor.fetchone()

    if not check_password_hash(user['password'], current_password):
        flash('Current password is incorrect!', 'danger')
        conn.close()
        return redirect(url_for('profile.index'))

    if new_password != confirm_password:
        flash('New passwords do not match!', 'danger')
        conn.close()
        return redirect(url_for('profile.index'))

    if len(new_password) < 6:
        flash('New password must be at least 6 characters!', 'danger')
        conn.close()
        return redirect(url_for('profile.index'))

    hashed = generate_password_hash(new_password)
    cursor.execute("UPDATE users SET password = ? WHERE id = ?", (hashed, current_user.id))
    conn.commit()
    conn.close()

    flash('Password changed successfully!', 'success')
    return redirect(url_for('profile.index'))