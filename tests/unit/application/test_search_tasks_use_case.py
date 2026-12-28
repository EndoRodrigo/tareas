import pytest

from domain.entities.task import Task
from application.use_cases.search_tasks import SearchTasksUseCase


def test_search_tasks_by_title(repository):
    repository.save(Task(title="Aprender Python"))

    use_case = SearchTasksUseCase(repository)

    result = use_case.execute("Python")

    assert len(result) == 1
    assert result[0].title == "Aprender Python"