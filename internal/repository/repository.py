from abc import ABC, abstractmethod
from internal.domain.model.entity import User, Attempt

class Repository(ABC):
    @abstractmethod
    def registrate_user(self, user: User):
        pass

    @abstractmethod
    def score_user_try(self, user: User, attempt: Attempt):
        pass

    @abstractmethod
    def get_user_tries(self, user: User) -> list[Attempt]:
        pass

    @abstractmethod
    def get_user_by_tg_id(self, tg_id: int) -> User:
        pass

