"""
models.py
Defines the Job hierarchy (parent + child classes).
Polymorphism: each subclass implements its own execute().
"""


class Job:
    """Parent/base class shared by all job types."""

    def __init__(self, job_id: int, description: str) -> None:
        self.job_id = job_id
        self.description = description
        self.status = "pending"

    def execute(self) -> None:
        """Must be overridden by subclasses."""
        raise NotImplementedError(
            "Each job must implement its own execution logic."
        )

    def mark_done(self) -> None:
        self.status = "completed"

    def __repr__(self) -> str:
        return (
            f"<Job id={self.job_id} "
            f"status={self.status} "
            f"desc='{self.description}'>"
        )


class EmailJob(Job):
    """Child class: sends an email."""

    def __init__(self, job_id: int, recipient: str) -> None:
        super().__init__(job_id, f"Send email to {recipient}")
        self.recipient = recipient

    def execute(self) -> None:
        print(f"Sending email to {self.recipient}...")
        # Status should NOT be updated here.
        # TaskManager.update_status() handles that after execution.


class DataProcessingJob(Job):
    """Child class: processes a dataset."""

    def __init__(self, job_id: int, dataset: str) -> None:
        super().__init__(job_id, f"Process dataset {dataset}")
        self.dataset = dataset

    def execute(self) -> None:
        print(f"Processing dataset {self.dataset}...")
        # Status should NOT be updated here.
        # TaskManager.update_status() handles that after execution.

class PriorityJob(Job):
    """Child class: represents a priority-based job."""

    def __init__(self, job_id: int, description: str, priority: str) -> None:
        super().__init__(job_id, description)
        self.priority = priority.lower()

    def execute(self) -> None:
        print(f"Running {self.priority}-priority job: {self.description}...")

    def __repr__(self) -> str:
        return (
            f"<PriorityJob id={self.job_id} "
            f"priority={self.priority} "
            f"status={self.status} "
            f"desc='{self.description}'>"
        )