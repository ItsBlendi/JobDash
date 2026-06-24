from flask import Flask, render_template, redirect, url_for, session
from flask_login import LoginManager, current_user
from config import Config
from models.user import User
from database import init_db

app = Flask(__name__)
app.config.from_object(Config)

# THIS IS THE FIX - Create tables on startup
init_db()

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'auth.login'
login_manager.login_message_category = 'info'

@login_manager.user_loader
def load_user(user_id):
    return User.get_by_id(int(user_id))

@app.context_processor
def inject_globals():
    if current_user.is_authenticated:
        from database import get_db
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) as count FROM saved_jobs WHERE user_id = ?", (current_user.id,))
        total_count = cursor.fetchone()['count']
        conn.close()
        seen_count = session.get('seen_saved_count', 0)
        new_count = max(0, total_count - seen_count)
        return dict(saved_count=new_count)
    return dict(saved_count=0)

# Import and register blueprints
from routes.auth import auth_bp
from routes.jobs import jobs_bp
from routes.dashboard import dashboard_bp
from routes.saved import saved_bp
from routes.api import api_bp
from routes.profile import profile_bp

app.register_blueprint(auth_bp)
app.register_blueprint(jobs_bp)
app.register_blueprint(dashboard_bp)
app.register_blueprint(saved_bp)
app.register_blueprint(api_bp)
app.register_blueprint(profile_bp)

@app.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard.index'))
    return redirect(url_for('auth.login'))

@app.route('/about')
def about():
    return render_template('about.html')

if __name__ == '__main__':
    app.run(debug=True)