import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd
from database import get_db
import os

class AnalyticsService:
    @staticmethod
    def generate_charts():
        conn = get_db()
        # Load jobs into a DataFrame
        df = pd.read_sql_query("SELECT * FROM jobs", conn)
        conn.close()

        if df.empty:
            return

        # Ensure directory exists
        path = 'static/charts'
        if not os.path.exists(path):
            os.makedirs(path)

        # 1. Category Chart (Bar Chart)
        plt.figure(figsize=(10, 6))
        df['category'].value_counts().plot(kind='bar', color='#e94560')
        plt.title('Jobs by Category')
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig(os.path.join(path, 'category_chart.png'))
        plt.close()

        # 2. Salary/Recent Chart (Line Chart - Jobs Added Over Time)
        plt.figure(figsize=(10, 6))
        df['date_only'] = pd.to_datetime(df['scraped_at']).dt.date
        df.groupby('date_only').size().plot(kind='line', marker='o', color='#1a1a2e', linewidth=2)
        plt.title('Job Scraping Activity Over Time')
        plt.grid(True, linestyle='--', alpha=0.7)
        plt.tight_layout()
        plt.savefig(os.path.join(path, 'timeline_chart.png'))
        plt.close()

        # 3. NEW: Job Type Distribution (Pie Chart)
        plt.figure(figsize=(8, 8))
        # Handle null values and normalize strings
        type_counts = df['job_type'].fillna('Unknown').value_counts()
        type_counts.plot(kind='pie', autopct='%1.1f%%', colors=['#e94560', '#1a1a2e', '#16213e', '#0f3460', '#533483'])
        plt.title('Job Type Distribution')
        plt.ylabel('')
        plt.tight_layout()
        plt.savefig(os.path.join(path, 'job_type_chart.png'))
        plt.close()