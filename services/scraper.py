import requests
from models.job import Job
from datetime import datetime

class JobScraper:
    def __init__(self):
        # We will use the Arbeitnow API - it's free and doesn't block scrapers
        self.url = "https://www.arbeitnow.com/api/job-board-api"

    def scrape_jobs(self):
        print(f"Fetching jobs from API...")
        try:
            response = requests.get(self.url)
            if response.status_code != 200:
                print(f"Failed to fetch data: {response.status_code}")
                return 0

            data = response.json()
            job_list = data.get('data', [])
            
            jobs_added = 0
            # Let's just take the first 20 jobs to start
            for item in job_list[:20]:
                try:
                    title = item.get('title')
                    company = item.get('company_name')
                    location = item.get('location', 'Remote')
                    # API doesn't always provide salary, so we set a default
                    salary = "Competitive" 
                    url = item.get('url')
                    description = item.get('description', 'No description provided.')[:200] + "..."
                    
                    # Tags/Category
                    tags = item.get('tags', [])
                    category = tags[0] if tags else "Software Development"
                    date_posted = datetime.now().strftime("%Y-%m-%d")

                    # Save to DB
                    Job.create(
                        title=title,
                        company=company,
                        location=location,
                        salary=salary,
                        job_type="Full-time",
                        category=category,
                        description=description,
                        url=url,
                        date_posted=date_posted
                    )
                    jobs_added += 1
                except Exception as e:
                    print(f"Error saving job: {e}")
                    continue
            
            print(f"Successfully added {jobs_added} jobs!")
            return jobs_added

        except Exception as e:
            print(f"Scraper error: {e}")
            return 0