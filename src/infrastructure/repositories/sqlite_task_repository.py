import sqlite3

from domain.entities.task import Task
from domain.repositories.task_repository import TaskRepository
from infrastructure.persistence.sqlite_task_data_source import SQLiteTaskDataSource


class SqliteTaskRepository(TaskRepository):

    def __init__(self, connection: sqlite3.Connection) -> None:
        self._data_source = SQLiteTaskDataSource(connection)

    def save(self, task: Task) -> Task:
        if task.id is None:
            task.id = self._data_source.insert(task)
        else:
            self._validate_task_id(task.id)

            updated = self._data_source.update(task)

            if not updated:
                raise RuntimeError(f"No existe una tarea con ID {task.id}.")

        return task

    def get_by_id(self, task_id: int) -> Task | None:
        self._validate_task_id(task_id)
        return self._data_source.get_by_id(task_id)

    def get_all(self) -> list[Task]:
        return self._data_source.get_all()

    def delete(self, task: Task) -> bool:
        self._validate_task_id(task.id)

        deleted = self._data_source.delete(task.id)

        if deleted:
            task.id = None

        return deleted

    def _validate_task_id(self, task_id: int) -> None:
        if isinstance(task_id, bool) or not isinstance(task_id, int):
            raise ValueError("El ID debe ser un entero.")

        if task_id <= 0:
            raise ValueError("El ID debe ser positivo.")


