from internal.repository.repository import Repository
from internal.domain.model.entity import User, Attempt

class InmemoryRepository(Repository):
    def __init__(self):
        self.data: dict[User, list[Attempt]] = {}

    def registrate_user(self, user: User):
        self.data[user] = []

    def score_user_try(self, user: User, attempt: Attempt):
        self.data[user].append(attempt)

    def get_user_tries(self, user: User) -> list[Attempt]:
        return self.data[user]

    def get_user_by_tg_id(self, tg_id: int) -> User | None:
        for i in self.data:
            if i.tg_id == tg_id:
                return i
        return None