class Task:
    """Represents a task in a project."""

    next_id = 1

    def __init__(self, title, project_id, assigned_to, status="pending", task_id=None):
        self.id = task_id if task_id is not None else Task.next_id
        self.title = title
        self.project_id = project_id
        self.assigned_to = assigned_to
        self.status = status
        Task.next_id = max(Task.next_id, self.id + 1)

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "project_id": self.project_id,
            "assigned_to": self.assigned_to,
            "status": self.status,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            title=data["title"],
            project_id=data["project_id"],
            assigned_to=data.get("assigned_to", None),
            status=data.get("status", "pending"),
            task_id=data["id"],
        )

    def mark_complete(self):
        self.status = "completed"

    def __str__(self):
        return f"{self.title} [{self.status}]"
