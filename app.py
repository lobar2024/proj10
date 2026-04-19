class File:
    def __init__(self, name):
        self.name = name
        self._permissions = {}

    def grant(self, user, perm):
        self._permissions[user] = perm

    def check(self, user):
        return self._permissions.get(user, "no access")
