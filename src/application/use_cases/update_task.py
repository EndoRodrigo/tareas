from domain.entities.task import Task
from domain.repositories.task_repository import TaskRepository


class UpdateTaskUseCase:
    """Caso de uso para crear tareas."""

    def __init__(self, repository: TaskRepository) -> None:
        self._repository = repository

    def execute(self, task_id: int, title: str, description: str = "") -> Task | None:
        task = self._repository.get_by_id(task_id)

        if task is None:
            return None

        task.update_details(title, description)
        return self._repository.save(task)