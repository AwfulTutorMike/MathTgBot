from unittest import expectedFailure

from internal.repository.postgres_repository import PostgresRepository
from internal.domain.model.entity import User, Attempt
from internal.domain.model.value_object import Verdict
from time import time
from datetime import datetime, UTC

import os
from dotenv import load_dotenv

load_dotenv()

postgres_repo = os.getenv("POSTGRES_CONNECTION")





def test_reg_user():
    imr = PostgresRepository(postgres_repo)
    imr.clear_by_tg_id(123)
    user = User(123, "Ivan", datetime.now(UTC))
    imr.registrate_user(user)
    expected = user

    assert imr.get_user_by_tg_id(123) == expected
    imr.clear_by_tg_id(123)

def test_score_user_try():
    imr = PostgresRepository(postgres_repo)
    imr.clear_by_tg_id(123)
    user = User(123, "Ivan", datetime.now(UTC))
    dt = datetime.now(UTC)
    attempt = Attempt(123, user, Verdict.OK, dt, "1+2", "3")
    imr.registrate_user(user)
    imr.score_user_try(attempt)
    expected = 1

    assert len(imr.get_user_tries(user)) == expected
    imr.clear_by_tg_id(123)

def test_empty_repo():
    imr = PostgresRepository(postgres_repo)
    imr.clear_by_tg_id(123)
    expected = None

    assert imr.get_user_by_tg_id(123) is expected
    imr.clear_by_tg_id(123)