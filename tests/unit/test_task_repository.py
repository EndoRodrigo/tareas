import pytest

from domain.repositories.task_repository import TaskRepository


def test_repository_cannot_be_instantiated() -> None:
    with pytest.raises(TypeError):
        TaskRepository()