from application.use_cases.get_task_by_id import GetTaskByIdUseCase
from domain.entities.task import Task
from infrastructure.repositories.in_memory_task_repository import InMemoryTaskRepository


def test_get_existing_task() -> None:
    repository = InMemoryTaskRepository()
    task = repository.save(Task(title="Aprender Python"))

    use_case = GetTaskByIdUseCase(repository)

    result = use_case.execute(task.id)

    assert result is not None
    assert result.id == task.id
    assert result.title == "Aprender Python"


def test_get_nonexistent_task() -> None:
    repository = InMemoryTaskRepository()
    use_case = GetTaskByIdUseCase(repository)

    result = use_case.execute(999)

    assert result is None
