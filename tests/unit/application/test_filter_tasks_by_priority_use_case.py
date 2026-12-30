import pytest
from application.use_cases.filter_tasks_by_priority import FilterTasksByPriorityUseCase
from domain.entities.task import Task
from domain.enums.priority import Priority
from domain.exceptions.domain_exceptions import InvalidTaskData


def test_filter_by_priority(repository):
    repository.save(Task(title="Aprender Python", priority=Priority.HIGH))
    repository.save(Task(title="Aprender Java", priority=Priority.CRITICAL))

    use_case = FilterTasksByPriorityUseCase(repository)
    tasks = use_case.execute(priority=Priority.HIGH)

    assert len(tasks) == 1
    assert tasks[0].title == "Aprender Python"
    assert tasks[0].priority == Priority.HIGH

def test_filter_tasks_by_priority_use_case_exception(repository):
    use_case = FilterTasksByPriorityUseCase(repository)
    with pytest.raises(InvalidTaskData):
        use_case.execute(priority="HIGH")

def test_filter_by_priority_multiple_tasks(repository):
    repository.save(Task(title="Aprender Python", priority=Priority.HIGH))
    repository.save(Task(title="Aprender Java", priority=Priority.CRITICAL))
    repository.save(Task(title="Aprender JS", priority=Priority.HIGH))

    use_case = FilterTasksByPriorityUseCase(repository)
    tasks = use_case.execute(priority=Priority.HIGH)

    assert len(tasks) == 2

    assert tasks[0].title == "Aprender Python"
    assert tasks[0].priority == Priority.HIGH

    assert tasks[1].title == "Aprender JS"
    assert tasks[1].priority == Priority.HIGH

def test_filter_by_priority_without_matches(repository):
    repository.save(Task(title="Aprender Python", priority=Priority.HIGH))
    repository.save(Task(title="Aprender Java", priority=Priority.CRITICAL))

    use_case = FilterTasksByPriorityUseCase(repository)
    tasks = use_case.execute(priority=Priority.LOW)

    assert len(tasks) == 0
    assert tasks == []

def test_filter_by_priority_with_empty_repository(repository):

    use_case = FilterTasksByPriorityUseCase(repository)
    tasks = use_case.execute(priority=Priority.LOW)

    assert len(tasks) == 0
    assert tasks == []

