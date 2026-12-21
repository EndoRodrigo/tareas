from domain.entities.task import Task
from domain.repositories.task_repository import TaskRepository


class DeleteTaskUseCase:
    def __init__(self, repository: TaskRepository) -> None:
        self._repository = repository

    def execute(self, task_id: int) -> bool:
        return self._repository.delete(task_id)