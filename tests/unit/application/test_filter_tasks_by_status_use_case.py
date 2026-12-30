import pytest

from application.use_cases.filter_tasks_by_status import FilterTasksByStatusUseCase
from domain.entities.task import Task
from domain.enums.task_status import TaskStatus
from domain.exceptions.domain_exceptions import InvalidTaskData


def test_filter_by_status(repository):
    repository.save(Task(title="Aprender Python", status=TaskStatus.IN_PROGRESS))
    repository.save(Task(title="Aprender Java", status=TaskStatus.PENDING))

    use_case = FilterTasksByStatusUseCase(repository)
    tasks = use_case.execute(status= TaskStatus.PENDING)

    assert len(tasks) == 1
    assert tasks[0].title == "Aprender Java"
    assert tasks[0].status == TaskStatus.PENDING

def test_filter_tasks_by_status_use_case_exception(repository):
    use_case = FilterTasksByStatusUseCase(repository)
    with pytest.raises(InvalidTaskData):
        use_case.execute(status="IN_PROGRESS")

def test_filter_by_status_multiple_tasks(repository):
    repository.save(Task(title="Aprender Python", status=TaskStatus.IN_PROGRESS))
    repository.save(Task(title="Aprender Java", status=TaskStatus.PENDING))
    repository.save(Task(title="Aprender JS", status=TaskStatus.PENDING))

    use_case = FilterTasksByStatusUseCase(repository)
    tasks = use_case.execute(status=TaskStatus.PENDING)

    assert len(tasks) == 2

    assert tasks[0].title == "Aprender Java"
    assert tasks[0].status == TaskStatus.PENDING

    assert tasks[1].title == "Aprender JS"
    assert tasks[1].status == TaskStatus.PENDING

def test_filter_by_status_without_matches(repository):
    repository.save(Task(title="Aprender Python", status=TaskStatus.PENDING))
    repository.save(Task(title="Aprender Java", status=TaskStatus.IN_PROGRESS))

    use_case = FilterTasksByStatusUseCase(repository)
    tasks = use_case.execute(status=TaskStatus.COMPLETED)

    assert len(tasks) == 0
    assert tasks == []

def test_filter_by_status_with_empty_repository(repository):

    use_case = FilterTasksByStatusUseCase(repository)
    tasks = use_case.execute(status=TaskStatus.PENDING)

    assert len(tasks) == 0
    assert tasks == []

