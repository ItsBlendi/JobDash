from database import get_db

class SavedJob:
    def __init__(self, id, user_id, job_id, status, saved_at=None):
        self.id = id
        self.user_id = user_id
        self.job_id = job_id
        self.status = status
        self.saved_at = saved_at

    @staticmethod
    def save(user_id, job_id):
        try:
            conn = get_db()
            cursor = conn.cursor()
            # Check if already saved
            cursor.execute('SELECT id FROM saved_jobs WHERE user_id=? AND job_id=?', (user_id, job_id))
            if cursor.fetchone():
                conn.close()
                return False  # Already saved
            cursor.execute('''
                INSERT INTO saved_jobs (user_id, job_id, status)
                VALUES (?, ?, 'saved')
            ''', (user_id, job_id))
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error saving job: {e}")
            return False

    @staticmethod
    def unsave(user_id, job_id):
        try:
            conn = get_db()
            cursor = conn.cursor()
            cursor.execute('DELETE FROM saved_jobs WHERE user_id=? AND job_id=?', (user_id, job_id))
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error unsaving job: {e}")
            return False

    @staticmethod
    def get_by_user(user_id):
        try:
            conn = get_db()
            cursor = conn.cursor()
            cursor.execute('''
                SELECT sj.*, j.title, j.company, j.location, j.salary, j.job_type
                FROM saved_jobs sj
                JOIN jobs j ON sj.job_id = j.id
                WHERE sj.user_id = ?
                ORDER BY sj.saved_at DESC
            ''', (user_id,))
            rows = cursor.fetchall()
            conn.close()
            return rows
        except Exception as e:
            print(f"Error fetching saved jobs: {e}")
            return []

    @staticmethod
    def update_status(user_id, job_id, status):
        try:
            valid_statuses = ['saved', 'applied', 'interview', 'rejected', 'offer']
            if status not in valid_statuses:
                return False
            conn = get_db()
            cursor = conn.cursor()
            cursor.execute('''
                UPDATE saved_jobs SET status = ?
                WHERE user_id = ? AND job_id = ?
            ''', (status, user_id, job_id))
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error updating status: {e}")
            return False

    @staticmethod
    def is_saved(user_id, job_id):
        try:
            conn = get_db()
            cursor = conn.cursor()
            cursor.execute('SELECT id FROM saved_jobs WHERE user_id=? AND job_id=?', (user_id, job_id))
            result = cursor.fetchone()
            conn.close()
            return result is not None
        except Exception as e:
            return False