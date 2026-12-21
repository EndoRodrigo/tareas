from copy import deepcopy

from domain.entities.task import Task
from domain.repositories.task_repository import TaskRepository


class InMemoryTaskRepository(TaskRepository):
    """Repositorio temporal de tareas en memoria."""

    def __init__(self) -> None:
        self._tasks: dict[int, Task] = {}
        self._next_id = 1

    def save(self, task: Task) -> Task:
        if task.id is None:
            task.id = self._next_id
        #elif task.id in self._tasks and self._tasks[task.id] is not task:
            #raise ValueError(f"Ya existe una tarea con ID {task.id}")

        self._tasks[task.id] = task
        self._next_id = max(self._next_id, task.id + 1)
        return task

    def get_by_id(self, task_id: int) -> Task | None:
        self._validate_task_id(task_id)
        task = self._tasks.get(task_id)
        return deepcopy(task) if task is not None else None

    def get_all(self) -> list[Task]:
        return deepcopy(list(self._tasks.values()))

    def delete(self, task_id: int) -> bool:
        self._validate_task_id(task_id)
        return self._tasks.pop(task_id, None) is not None

    def _validate_task_id(self, task_id: int) -> None:
        if isinstance(task_id, bool) or not isinstance(task_id, int):
            raise ValueError("El ID debe ser un número entero.")

        if task_id <= 0:
            raise ValueError("El ID debe ser positivo.")
