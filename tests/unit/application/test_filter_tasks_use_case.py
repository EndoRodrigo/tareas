import pytest

from domain.entities.task import Task
from application.use_cases.search_tasks import SearchTasksUseCase


def test_search_tasks_by_title(repository):
    repository.save(Task(title="Aprender Python"))

    use_case = SearchTasksUseCase(repository)

    result = use_case.execute("Python")

    assert len(result) == 1
    assert result[0].title == "Aprender Python"

def test_search_tasks_by_description(repository):
    repository.save(Task(title="Aprender a programar", description="Leuagje de prigramacion python"))

    use_case = SearchTasksUseCase(repository)

    result = use_case.execute("Python")

    assert len(result) == 1
    assert result[0].description == "Leuagje de prigramacion python"

def test_search_tasks_is_case_insensitive(repository):
    repository.save(Task(title="Aprender Python"))
    use_case = SearchTasksUseCase(repository)
    result = use_case.execute("PYTHON")
    assert len(result) == 1
    assert result[0].title == "Aprender Python"

def test_search_tasks_strips_query_whitespace(repository):
    repository.save(Task(title="Aprender Python"))
    use_case = SearchTasksUseCase(repository)
    result = use_case.execute("     Python      ")
    assert len(result) == 1
    assert result[0].title == "Aprender Python"

def test_search_tasks_with_empty_query_returns_all(repository):
    repository.save(Task(title="Aprender Python"))
    repository.save(Task(title="Aprender Java"))
    repository.save(Task(title="Aprender JS"))
    use_case = SearchTasksUseCase(repository)
    result = use_case.execute("")
    assert len(result) == 3
    assert result[0].title == "Aprender Python"
    assert result[1].title == "Aprender Java"
    assert result[2].title == "Aprender JS"
    assert isinstance(result, list)
    assert all(isinstance(task, Task) for task in result)

def test_search_tasks_with_space_query_returns_all(repository):
    repository.save(Task(title="Aprender Python"))
    repository.save(Task(title="Aprender Java"))
    repository.save(Task(title="Aprender JS"))
    use_case = SearchTasksUseCase(repository)
    result = use_case.execute("                                         ")
    assert len(result) == 3
    assert result[0].title == "Aprender Python"
    assert result[1].title == "Aprender Java"
    assert result[2].title == "Aprender JS"
    assert isinstance(result, list)
    assert all(isinstance(task, Task) for task in result)

def test_search_tasks_without_matches_returns_empty_list(repository):
    repository.save(Task(title="Aprender Python", description="Leuagje de prigramacion python"))
    repository.save(Task(title="Aprender Java", description="Leuagje de prigramacion python"))
    repository.save(Task(title="Aprender JS", description="Leuagje de prigramacion js"))
    use_case = SearchTasksUseCase(repository)
    result = use_case.execute("Hola")
    assert result == []

def test_search_tasks_with_empty_repository_returns_empty_list(repository):
    use_case = SearchTasksUseCase(repository)
    result = use_case.execute("Hola")
    assert result == []


