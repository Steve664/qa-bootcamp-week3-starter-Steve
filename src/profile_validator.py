class User:
    def __init__(self, id, username, settings=None):
        self.id = id
        self.username = username
        self.settings = settings


john = User(id=1, username="john", settings={"notifications": True})
jane = User(id=2, username="jane")
toby = User(id=3, username="Toby", settings={"notifications": False})


def is_notified(user):
    return bool(user.settings and user.settings.get("notifications") is True)


print(is_notified(john))  # True
print(is_notified(jane))  # False
print(is_notified(toby))  # False