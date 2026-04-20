"""
app.py
Build a few jobs, register them, run them, print a summary.
"""

from models import EmailJob, DataProcessingJob, PriorityJob
from task_manager import TaskManager
from executor import Executor


def build_jobs():
    return [
        PriorityJob(1, "System security alert", "high"),
        EmailJob(2, "user@example.com"),
        DataProcessingJob(3, "dataset_A"),
        PriorityJob(4, "Generate weekly report", "medium"),
        EmailJob(5, "admin@example.com"),
        DataProcessingJob(6, "dataset_B"),
    ]

def sort_jobs_by_priority(jobs):
    priority_order = {"high": 0, "medium": 1, "low": 2}

    return sorted(
        jobs,
        key=lambda job: priority_order.get(getattr(job, "priority", "low"), 3)
    )


if __name__ == "__main__":
    jobs = sort_jobs_by_priority(build_jobs())
    manager = TaskManager()

    # Add all jobs (initially "pending")
    for job in jobs:
        manager.add_job(job)

    # Run jobs with Executor (pass manager so statuses update)
    Executor(jobs, manager).run()

    # Print summary 
    print("\n=== SUMMARY ===")
    print(f"Pending: {len(manager.get_jobs_by_status('pending'))}")
    print(f"Completed: {len(manager.get_jobs_by_status('completed'))}")
    print(f"Failed: {len(manager.get_jobs_by_status('failed'))}")