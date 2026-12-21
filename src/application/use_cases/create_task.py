from domain.entities.task import Task
from domain.repositories.task_repository import TaskRepository


class CreateTaskUseCase:
    """Caso de uso para crear tareas."""

    def __init__(self, repository: TaskRepository) -> None:
        self._repository = repository

    def execute(self,title: str, description: str = "",) -> Task:
        task = Task(title=title,description=description,)
        return self._repository.save(task)