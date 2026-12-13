from dataclasses import dataclass
from datetime import datetime

from internal.domain.model.value_object import Verdict


@dataclass
class User:
    tg_id: int
    name: str
    surname: str

    def __hash__(self):
        return self.tg_id


@dataclass
class Attempt:
    attempt_id: int
    user: User
    verdict: Verdict
    timestamp: datetime
    example: str
    answer: str
