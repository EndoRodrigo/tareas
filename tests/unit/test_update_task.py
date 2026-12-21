import pytest

from application.use_cases.update_task import UpdateTaskUseCase
from domain.entities.task import Task
from domain.enums.priority import Priority
from domain.enums.task_status import TaskStatus
from domain.exceptions.domain_exceptions import InvalidTaskData
from infrastructure.repositories.in_memory_task_repository import InMemoryTaskRepository


def test_update_existing_task() -> None:
    repository = InMemoryTaskRepository()
    task = repository.save(Task(title="Título original"))

    use_case = UpdateTaskUseCase(repository)

    result = use_case.execute(
        task_id=task.id,
        title="Título actualizado",
        description="Nueva descripción",
    )

    assert result is not None
    assert result.title == "Título actualizado"
    assert result.description == "Nueva descripción"


def test_update_nonexistent_task() -> None:
    repository = InMemoryTaskRepository()
    use_case = UpdateTaskUseCase(repository)

    result = use_case.execute(
        task_id=999,
        title="Nueva tarea",
    )

    assert result is None


def test_update_with_invalid_title() -> None:
    repository = InMemoryTaskRepository()
    task = repository.save(Task(title="Título original"))

    use_case = UpdateTaskUseCase(repository)

    with pytest.raises(InvalidTaskData):
        use_case.execute(
            task_id=task.id,
            title="   ",
        )


def test_update_title_preserves_priority_and_status() -> None:
    repository = InMemoryTaskRepository()

    task = repository.save(Task(title="Pruebas de status",description="Nueva",priority=Priority.HIGH,))

    task_id = task.id

    # Preparar el estado inicial.
    stored_task = repository.get_by_id(task_id)
    assert stored_task is not None

    stored_task.complete()
    repository.save(stored_task)

    # Ejecutar el caso de uso.
    use_case = UpdateTaskUseCase(repository)

    result = use_case.execute(
        task_id=task_id,
        title="Pruebas de status v2",
    )

    # Verificar resultados.
    assert result is not None
    assert result.title == "Pruebas de status v2"
    assert result.priority == Priority.HIGH
    assert result.status == TaskStatus.COMPLETED