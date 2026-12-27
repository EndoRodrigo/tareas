from domain.entities.task import Task
from infrastructure.repositories.in_memory_task_repository import InMemoryTaskRepository


def test_save_task() -> None:
    repository = InMemoryTaskRepository()
    task = Task(title="Aprender Clean Architecture")

    saved_task = repository.save(task)

    assert saved_task.id == 1
    assert repository.get_by_id(1) == task


def test_get_all_tasks() -> None:
    repository = InMemoryTaskRepository()

    repository.save(Task(title="Python"))
    repository.save(Task(title="SQLite"))

    tasks = repository.get_all()

    assert len(tasks) == 2


def test_delete_task() -> None:
    repository = InMemoryTaskRepository()
    task = repository.save(Task(title="Eliminar tarea"))

    result = repository.delete(task)

    assert result is True
    assert repository.get_by_id(task.id) is None


def test_delete_nonexistent_task() -> None:
    repository = InMemoryTaskRepository()

    assert repository.delete(Task(id=99,title="Pruebas de regresion")) is False


def test_save_existing_task_updates_it() -> None:
    repository = InMemoryTaskRepository()
    task = repository.save(Task(title="Título original"))

    task.title = "Título actualizado"
    repository.save(task)

    assert repository.get_by_id(task.id).title == "Título actualizado"