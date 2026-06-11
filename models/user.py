from models.person import Person


class User(Person):
    """Represents a user in the project management system."""

    next_id = 1

    def __init__(self, name, email, user_id=None):
        super().__init__(name, email)
        self.id = user_id if user_id is not None else User.next_id
        User.next_id = max(User.next_id, self.id + 1)

    def to_dict(self):
        return {"id": self.id, "name": self.name, "email": self.email}

    @classmethod
    def from_dict(cls, data):
        return cls(name=data["name"], email=data.get("email", ""), user_id=data["id"])

    def __str__(self):
        return f"{self.name} <{self.email}>"
