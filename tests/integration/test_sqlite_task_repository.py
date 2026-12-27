import sqlite3
import pytest

from datetime import datetime, UTC, date

from domain.entities import task
from domain.entities.task import Task
from domain.enums.priority import Priority
from domain.enums.task_status import TaskStatus
from domain.exceptions.domain_exceptions import InvalidTaskData
from infrastructure.repositories.sqlite_task_repository import SqliteTaskRepository


def test_sqlite_task_repository():
    connection = sqlite3.connect(":memory:")

    try:
        repository = SqliteTaskRepository(connection)

        task = Task(
            title="Aprender SQLite",
            priority=Priority.HIGH,
            tags={"Python", "Backend"},
            metadata={"origen": "curso"},
        )

        task = repository.save(task)

        task.update_title("Actualizacion del titulo")

        task = repository.save(task)

        get_task = repository.get_by_id(task.id)

        assert get_task is not None
        assert get_task.title == "Actualizacion del titulo"
        assert len(repository.get_all()) == 1

    finally:
        connection.close()

def test_delete_task():
    connection = sqlite3.connect(":memory:")
    try:
        repository = SqliteTaskRepository(connection)
        task = Task(
            title="Aprender SQLite",
            priority=Priority.HIGH,
            tags={"Python", "Backend"},
            metadata={"origen": "curso"},
        )
        task = repository.save(task)
        deleted = repository.delete(task)
        get_task = repository.get_all()
        assert deleted is True
        assert get_task is not None
    finally:
        connection.close()

def test_delete_task_clears_id():
    connection = sqlite3.connect(":memory:")
    try:
        repository = SqliteTaskRepository(connection)
        task = Task(title="Aprender SQLite")

        repository.save(task)
        assert task.id is not None

        deleted = repository.delete(task)

        assert deleted is True
        assert task.id is None
        assert repository.get_all() == []
    finally:
        connection.close()


def test_delete_nonexistent_task_preserves_id():
    connection = sqlite3.connect(":memory:")

    try:
        repository = SqliteTaskRepository(connection)
        task = Task(id=99, title="Aprender SQLite")

        deleted = repository.delete(task)

        assert deleted is False
        assert task.id == 99
        assert repository.get_all() == []

    finally:
        connection.close()


def test_update_nonexistent_task_raises_error():
    connection = sqlite3.connect(":memory:")

    try:
        repository = SqliteTaskRepository(connection)
        task = Task(id=99, title="Aprender SQLite")

        with pytest.raises(RuntimeError):
            repository.save(task)

        assert repository.get_all() == []

    finally:
        connection.close()


def test_sqlite_preserves_task_data_types():
    connection = sqlite3.connect(":memory:")

    try:
        repository = SqliteTaskRepository(connection)

        task = Task(
            title="Aprender SQLite",
            description="Pruebas de regresion",
            priority=Priority.HIGH,
            status=TaskStatus.IN_PROGRESS,
            tags={"Python", "Backend"},
            metadata={"origen": "curso"},
            created_at=datetime.now(UTC),
            due_date=date(2027, 1, 15),
            estimated_hours=3.5,
        )

        task = repository.save(task)

        get_task = repository.get_by_id(task.id)

        assert get_task is not None
        assert get_task.title == task.title
        assert get_task.description == task.description
        assert get_task.priority == task.priority
        assert get_task.status == task.status
        assert get_task.tags == task.tags
        assert get_task.metadata == task.metadata
        assert get_task.created_at == task.created_at
        assert get_task.due_date == task.due_date
        assert get_task.estimated_hours == task.estimated_hours
        assert isinstance(get_task.due_date, date)
        assert isinstance(get_task.estimated_hours, float)

        assert len(repository.get_all()) == 1

    finally:
        connection.close()

def test_sqlite_preserves_none_due_date():
    connection = sqlite3.connect(":memory:")
    try:
        repository = SqliteTaskRepository(connection)
        task = Task(title="Tarea de pruebas")
        task = repository.save(task)
        get_task = repository.get_by_id(task.id)
        assert isinstance(get_task, Task)
        assert get_task.due_date is None
    finally:
        connection.close()

def test_get_nonexistent_task_returns_none():
    connection = sqlite3.connect(":memory:")
    try:
        repository = SqliteTaskRepository(connection)
        get_task = repository.get_by_id(99)
        assert get_task is None


    finally:
        connection.close()

def test_get_by_id_rejects_negative_id():
    connection = sqlite3.connect(":memory:")
    try:
        repository = SqliteTaskRepository(connection)

        with pytest.raises(InvalidTaskData):
            repository.get_by_id(-9)

    finally:
        connection.close()

def test_get_by_id_rejects_boolean_id():
    connection = sqlite3.connect(":memory:")
    try:
        repository = SqliteTaskRepository(connection)

        with pytest.raises(InvalidTaskData):
            repository.get_by_id(True)

    finally:
        connection.close()

def test_get_by_id_rejects_string_id():
    connection = sqlite3.connect(":memory:")
    try:
        repository = SqliteTaskRepository(connection)

        with pytest.raises(InvalidTaskData):
            repository.get_by_id("TRR")

    finally:
        connection.close()

def test_get_by_id_rejects_float_id():
    connection = sqlite3.connect(":memory:")
    try:
        repository = SqliteTaskRepository(connection)

        with pytest.raises(InvalidTaskData):
            repository.get_by_id(1.5)

    finally:
        connection.close()

def test_save_rejects_boolean_id():
    connection = sqlite3.connect(":memory:")
    try:
        repository = SqliteTaskRepository(connection)
        task = Task(title="Tarea de pruebas")
        task.id = True

        with pytest.raises(InvalidTaskData):
            repository.save(task)

    finally:
        connection.close()

def test_save_rejects_negative_id():
    connection = sqlite3.connect(":memory:")
    try:
        repository = SqliteTaskRepository(connection)
        task = Task(title="Tarea de pruebas")
        task.id = -1

        with pytest.raises(InvalidTaskData):
            repository.save(task)

    finally:
        connection.close()

def test_delete_rejects_boolean_id():
    connection = sqlite3.connect(":memory:")
    try:
        repository = SqliteTaskRepository(connection)
        task = Task(title="Tarea de pruebas")
        task.id = True

        with pytest.raises(InvalidTaskData):
            repository.delete(task)

    finally:
        connection.close()

def test_delete_rejects_boolean_idd():
    connection = sqlite3.connect(":memory:")
    try:
        repository = SqliteTaskRepository(connection)
        #task.id = True

        with pytest.raises(InvalidTaskData):
            task = Task(id=True, title="Tarea de pruebas")
            repository.delete(task)

    finally:
        connection.close()


def test_delete_rejects_boolean_id_option():
    connection = sqlite3.connect(":memory:")
    try:
        repository = SqliteTaskRepository(connection)
        task = Task(title="Tarea de pruebas")
        task.id = True

        with pytest.raises(InvalidTaskData):
            repository.delete(task)

    finally:
        connection.close()

def test_delete_rejects_negative_id():
    connection = sqlite3.connect(":memory:")
    try:
        repository = SqliteTaskRepository(connection)
        task = Task(title="Tarea de pruebas")
        task.id = -5

        with pytest.raises(InvalidTaskData):
            repository.delete(task)

    finally:
        connection.close()


def test_delete_returns_false_when_task_does_not_exist():
    connection = sqlite3.connect(":memory:")
    try:
        repository = SqliteTaskRepository(connection)
        task = Task(id=99 ,title="Tarea de pruebas")

        data = repository.delete(task)
        assert data is False
        assert task.id == 99

    finally:
        connection.close()

def test_delete_successfully_resets_task_id():
    connection = sqlite3.connect(":memory:")
    try:
        repository = SqliteTaskRepository(connection)
        task = Task(title="Tarea de pruebas")

        saved = repository.save(task)

        assert saved.id is not None

        data = repository.delete(saved)

        assert data is True
        assert saved.id is None
        assert repository.get_all() == []

    finally:
        connection.close()
