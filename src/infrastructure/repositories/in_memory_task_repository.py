from copy import deepcopy

from domain.entities.task import Task
from domain.repositories.task_repository import TaskRepository
from domain.validators.task_id_validator import validate_task_id


class InMemoryTaskRepository(TaskRepository):
    """Repositorio temporal de tareas en memoria."""

    def __init__(self) -> None:
        self._tasks: dict[int, Task] = {}
        self._next_id = 1

    def save(self, task: Task) -> Task:
        if task.id is None:
            task.id = self._next_id
            self._next_id += 1
        else:
            validate_task_id(task.id)

            if task.id not in self._tasks:
                raise RuntimeError(
                    f"No existe una tarea con ID {task.id}."
                )

        self._tasks[task.id] = deepcopy(task)
        return deepcopy(task)

    def get_by_id(self, task_id: int) -> Task | None:
        validate_task_id(task_id)
        task = self._tasks.get(task_id)
        return deepcopy(task) if task is not None else None

    def get_all(self) -> list[Task]:
        return deepcopy(list(self._tasks.values()))

    def delete(self, task: Task) -> bool:
        validate_task_id(task.id)
        return self._tasks.pop(task.id, None) is not None

