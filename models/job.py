from database import get_db

class Job:
    def __init__(self, id, title, company, location, salary, job_type, category, description, url, date_posted, scraped_at=None):
        self.id = id
        self.title = title
        self.company = company
        self.location = location
        self.salary = salary
        self.job_type = job_type
        self.category = category
        self.description = description
        self.url = url
        self.date_posted = date_posted
        self.scraped_at = scraped_at

    @staticmethod
    def create(title, company, location, salary, job_type, category, description, url, date_posted):
        try:
            conn = get_db()
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO jobs (title, company, location, salary, job_type, category, description, url, date_posted)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (title, company, location, salary, job_type, category, description, url, date_posted))
            conn.commit()
            job_id = cursor.lastrowid
            conn.close()
            return job_id
        except Exception as e:
            print(f"Error creating job: {e}")
            return None

    @staticmethod
    def get_by_id(job_id):
        try:
            conn = get_db()
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM jobs WHERE id = ?', (job_id,))
            row = cursor.fetchone()
            conn.close()
            if row:
                return Job(*row)
            return None
        except Exception as e:
            print(f"Error fetching job: {e}")
            return None

    @staticmethod
    def get_all(limit=50):
        try:
            conn = get_db()
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM jobs ORDER BY scraped_at DESC LIMIT ?', (limit,))
            rows = cursor.fetchall()
            conn.close()
            return [Job(*row) for row in rows]
        except Exception as e:
            print(f"Error fetching jobs: {e}")
            return []

    @staticmethod
    def search(keyword=None, location=None, job_type=None, category=None):
        try:
            conn = get_db()
            cursor = conn.cursor()
            query = 'SELECT * FROM jobs WHERE 1=1'
            params = []

            if keyword:
                query += ' AND (title LIKE ? OR description LIKE ? OR company LIKE ?)'
                params.extend([f'%{keyword}%', f'%{keyword}%', f'%{keyword}%'])
            if location:
                query += ' AND location LIKE ?'
                params.append(f'%{location}%')
            if job_type:
                query += ' AND job_type = ?'
                params.append(job_type)
            if category:
                query += ' AND category = ?'
                params.append(category)

            query += ' ORDER BY scraped_at DESC'
            cursor.execute(query, params)
            rows = cursor.fetchall()
            conn.close()
            return [Job(*row) for row in rows]
        except Exception as e:
            print(f"Error searching jobs: {e}")
            return []

    @staticmethod
    def get_categories():
        try:
            conn = get_db()
            cursor = conn.cursor()
            cursor.execute('SELECT DISTINCT category FROM jobs WHERE category IS NOT NULL')
            rows = cursor.fetchall()
            conn.close()
            return [row[0] for row in rows]
        except Exception as e:
            print(f"Error fetching categories: {e}")
            return []

    @staticmethod
    def count():
        try:
            conn = get_db()
            cursor = conn.cursor()
            cursor.execute('SELECT COUNT(*) FROM jobs')
            count = cursor.fetchone()[0]
            conn.close()
            return count
        except Exception as e:
            return 0