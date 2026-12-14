from apscheduler.schedulers.background import BackgroundScheduler
from app.jobs.generate_monthly_bills import generate_monthly_bills_job

scheduler = BackgroundScheduler()
scheduler.add_job(generate_monthly_bills_job, trigger="cron", day=1, hour=0, minute=0)
