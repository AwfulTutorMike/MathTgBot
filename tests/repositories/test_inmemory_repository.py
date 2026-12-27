from unittest import expectedFailure

from internal.repository.inmemory_repository import InmemoryRepository
from internal.domain.model.entity import User, Attempt
from internal.domain.model.value_object import Verdict
from time import time
from datetime import datetime, UTC




def test_reg_user():
    imr = InmemoryRepository()
    user = User(123, "Ivan", datetime.now(UTC))
    imr.registrate_user(user)
    expected = user

    assert imr.get_user_by_tg_id(123) == expected

def test_score_user_try():
    imr = InmemoryRepository()
    user = User(123, "Ivan", datetime.now(UTC))
    epoch_time = time()
    dt = datetime.fromtimestamp(epoch_time)
    attempt = Attempt(123, user, Verdict.OK, dt, "1+2", "3")
    imr.registrate_user(user)
    imr.score_user_try(attempt)
    expected = 1

    assert len(imr.data[user]) == expected

def test_empty_repo():
    imr = InmemoryRepository()
    expected = None

    assert imr.get_user_by_tg_id(123) is expected