from application.use_cases.delite_task import DeleteTaskUseCase
from domain.entities.task import Task
from infrastructure.repositories.in_memory_task_repository import InMemoryTaskRepository


def test_delete_existing_task() -> None:
    repository = InMemoryTaskRepository()
    task = repository.save(Task(title="Eliminar tarea"))

    use_case = DeleteTaskUseCase(repository)

    result = use_case.execute(task)

    assert result is True
    assert repository.get_by_id(task.id) is None


def test_delete_nonexistent_task() -> None:
    repository = InMemoryTaskRepository()
    use_case = DeleteTaskUseCase(repository)
    task = Task(id=999,title="Eliminar tarea")
    result = use_case.execute(task)

    assert result is False
