import sqlite3

from domain.entities.task import Task
from domain.enums.priority import Priority
from infrastructure.persistence.sqlite_task_data_source import SQLiteTaskDataSource


def test_sqlite_task_data_source():
    connection = sqlite3.connect(":memory:")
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

def test_get_all_returns_tasks():
    connection = sqlite3.connect(":memory:")
    data_source = SQLiteTaskDataSource(connection)
    task1 = Task(title="Aprender Python")
    task2 = Task(title="Aprender SQLite")

    data_source.insert(task1)
    data_source.insert(task2)

    tasks = data_source.get_all()

    assert len(tasks) == 2
    assert all(isinstance(task, Task) for task in tasks)

#def test_delete_task():
    #connection = sqlite3.connect(":memory:")
    #datasource = SQLiteTaskDataSource(connection)
    #task = Task(title="Aprender Python")
    #task_id = datasource.insert(task)
    #task_delite = datasource.delete(task_id.)
    #assert task_delite != 0 **


