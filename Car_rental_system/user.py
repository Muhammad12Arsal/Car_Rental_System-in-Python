class User:
    def __init__(self, username, password, wallet=0):
        self.username = username          # string, unique username
        self.password = password          # string, password (store safely in real apps)
        self.wallet = wallet              # int or float, wallet balance

    def to_dict(self):
        return {
            "username": self.username,
            "password": self.password,
            "wallet": self.wallet
        }

    @staticmethod
    def from_dict(data):
        return User(
            username=data.get("username"),
            password=data.get("password"),
            wallet=data.get("wallet", 0)
        )
