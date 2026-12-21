from domain.entities.task import Task
from domain.repositories.task_repository import TaskRepository


class ListTasksUseCase:
    """Caso de uso para listar tareas."""

    def __init__(self, repository: TaskRepository) -> None:
        self._repository = repository

    def execute(self) -> list[Task]:
        return self._repository.get_all()