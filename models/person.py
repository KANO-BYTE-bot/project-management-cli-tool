class Person:
    """Base class for human-managed entities in the CLI."""

    def __init__(self, name, email=""):
        self.name = name
        self.email = email

    def display_name(self):
        return self.name
