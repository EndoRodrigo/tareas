import sqlite3

from domain.entities.task import Task
from domain.enums.priority import Priority
from infrastructure.persistence.sqlite_task_data_source import SQLiteTaskDataSource


def test_sqlite_task_data_source():
    connection = sqlite3.connect(":memory:")
    datasource = SQLiteTaskDataSource(connection)
    datasource = SQLiteTaskDataSource(connection)

    task = Task(
        title="Aprender SQLite",
        priority=Priority.HIGH,
        tags={"Python", "Backend"},
        metadata={"origen": "curso"},
    )

    task_id = datasource.insert(task)
    get_task = datasource.get_by_id(task_id)

    assert get_task is not None
    assert task_id == get_task.id
    assert task.title == get_task.title
    assert task.priority == get_task.priority
    assert task.tags == get_task.tags
    assert task.metadata == get_task.metadata

    connection.close()


