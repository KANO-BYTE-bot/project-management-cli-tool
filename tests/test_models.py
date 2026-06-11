from models.person import Person
from models.user import User
from models.project import Project
from models.task import Task


def test_user_inherits_person():
    user = User(name="Alex", email="alex@example.com")

    assert isinstance(user, Person)


def test_relations_are_stored_on_objects():
    user = User(name="Alex", email="alex@example.com")
    project = Project(title="CLI Tool", description="Build CLI", user_id=user.id, due_date="2026-06-20")
    task = Task(title="Implement add-task", project_id=project.id, assigned_to=user.id)

    assert user.id == project.user_id
    assert project.id == task.project_id
    assert task.assigned_to == user.id
    assert task.status == "pending"
