import sqlite3
import pytest

from infrastructure.repositories.in_memory_task_repository import InMemoryTaskRepository
from infrastructure.repositories.sqlite_task_repository import SqliteTaskRepository


@pytest.fixture(params=["memory", "sqlite"])
def repository(request):
    if request.param == "memory":
        yield InMemoryTaskRepository()
        return

    connection = sqlite3.connect(":memory:")

    try:
        repo = SqliteTaskRepository(connection)
        yield repo
    finally:
        connection.close()