class Project:
    """Represents a project owned by a user."""

    next_id = 1

    def __init__(self, title, description, user_id, due_date, project_id=None):
        self.id = project_id if project_id is not None else Project.next_id
        self.title = title
        self.description = description
        self.user_id = user_id
        self.due_date = due_date
        Project.next_id = max(Project.next_id, self.id + 1)

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "user_id": self.user_id,
            "due_date": self.due_date,
            "tasks": [],
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            title=data["title"],
            description=data.get("description", ""),
            user_id=data["user_id"],
            due_date=data.get("due_date", ""),
            project_id=data["id"],
        )

    def __str__(self):
        return f"{self.title} (due {self.due_date})"
