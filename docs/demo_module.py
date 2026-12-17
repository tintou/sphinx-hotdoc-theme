"""Sample module used to demonstrate autodoc rendering."""


class Greeter:
    """Greets people.

    :param greeting: The greeting word to use.
    """

    def __init__(self, greeting="Hello"):
        self.greeting = greeting

    def greet(self, name, excited=False):
        """Return a greeting for *name*.

        :param name: Who to greet.
        :param excited: Add an exclamation mark.
        :returns: The greeting text.
        :raises ValueError: If *name* is empty.
        """
        if not name:
            raise ValueError("name must not be empty")
        return f"{self.greeting}, {name}{'!' if excited else '.'}"


def add(a, b):
    """Return ``a + b``."""
    return a + b
