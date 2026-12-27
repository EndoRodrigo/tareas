import sqlite3
import pytest

from domain.entities.task import Task
from domain.exceptions.domain_exceptions import InvalidTaskData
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

def test_repository_contract_get_all(repository):
    task = Task(title="Aprender Python")

    repository.save(task)

    tasks = repository.get_all()

    assert len(tasks) == 1
    assert isinstance(tasks[0], Task)
    assert tasks[0].title == "Aprender Python"

def test_repository_contract_delete_nonexistent_task(repository):
    task = Task(id=999, title="Aprender Python")

    deletd = repository.delete(task)

    assert deletd is False
    assert task.id == 999
    assert task.title == "Aprender Python"

def test_repository_contract_delete_existing_task(repository):
    task = Task(title="Aprender Python")
    saved_task = repository.save(task)

    task_id = saved_task.id
    deleted = repository.delete(saved_task)

    assert deleted is True
    #assert saved_task.id is None
    assert repository.get_by_id(task_id) is None
    assert repository.get_all() == []

def test_repository_contract_rejects_boolean_id(repository):
    task = Task(title="Aprender Python")
    task.id = True

    with pytest.raises(InvalidTaskData):
        repository.delete(task)

def test_repository_contract_rejects_string_id(repository):
    task = Task(title="Aprender Python")
    task.id = "123"

    with pytest.raises(InvalidTaskData):
        repository.delete(task)

def test_repository_contract_rejects_float_id(repository):
    task = Task(title="Aprender Python")
    task.id = 1.25

    with pytest.raises(InvalidTaskData):
        repository.delete(task)


def test_repository_contract_get_nonexistent_task(repository):
    task = repository.get_by_id(999)
    assert task is None

def test_repository_contract_get_existing_task(repository):
    task = Task(title="Aprender Python")
    saved_task = repository.save(task)
    get_task = repository.get_by_id(saved_task.id)
    assert get_task is not None
    assert isinstance(get_task, Task)
    assert get_task.title == "Aprender Python"
    assert get_task.id == saved_task.id

def test_repository_contract_get_by_id_rejects_boolean(repository):
    with pytest.raises(InvalidTaskData):
        repository.get_by_id(True)

def test_repository_contract_get_by_id_rejects_string(repository):
    with pytest.raises(InvalidTaskData):
        repository.get_by_id("tr")

def test_repository_contract_get_by_id_rejects_float(repository):
    with pytest.raises(InvalidTaskData):
        repository.get_by_id(99.99)

def test_repository_contract_save_updates_existing_task(repository):
    task = repository.save(Task(title="Aprender Python"))
    original_id = task.id

    task.title = "Aprender Python avanzado"
    repository.save(task)

    get_task = repository.get_by_id(original_id)

    assert get_task is not None
    assert get_task.title == "Aprender Python avanzado"
    assert get_task.id == original_id
    assert len(repository.get_all()) == 1

def test_repository_contract_save_raises_error_for_nonexistent_id(repository):
    task = Task(id=999, title="Tarea inexistente")

    with pytest.raises(RuntimeError):
        repository.save(task)

def test_repository_contract_failed_update_does_not_affect_next_id(repository):
    task_1 = repository.save(Task(title="Tarea 1"))
    task_2 = repository.save(Task(title="Tarea 2"))

    nonexistent_task = Task(id=999, title="Tarea inexistente")

    with pytest.raises(RuntimeError):
        repository.save(nonexistent_task)

    new_task = repository.save(Task(title="Tarea 3"))

    assert task_1.id == 1
    assert task_2.id == 2
    assert new_task.id == 3

def test_repository_contract_save_returns_independent_copy(repository):
    saved_task = repository.save(
        Task(title="Aprender Python")
    )

    saved_task.title = "Título modificado"

    stored_task = repository.get_by_id(saved_task.id)

    assert stored_task is not None
    assert stored_task.title == "Aprender Python"

def test_repository_contract_get_by_id_returns_independent_copy(repository):
    task = repository.save(
        Task(title="Aprender Python")
    )

    retrieved_task = repository.get_by_id(task.id)

    assert retrieved_task is not None

    retrieved_task.title = "Título modificado"

    second_retrieval = repository.get_by_id(task.id)

    assert second_retrieval is not None
    assert second_retrieval.title == "Aprender Python"

def test_repository_contract_get_all_returns_independent_copies(repository):
    repository.save(Task(title="Tarea 1"))
    repository.save(Task(title="Tarea 2"))

    tasks = repository.get_all()

    tasks[0].title = "Título modificado"

    new_tasks = repository.get_all()

    assert new_tasks[0].title == "Tarea 1"
    assert new_tasks[1].title == "Tarea 2"