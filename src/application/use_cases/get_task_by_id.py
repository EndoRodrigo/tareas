from domain.entities.task import Task
from domain.repositories.task_repository import TaskRepository


class GetTaskByIdUseCase:
    def __init__(self, repository: TaskRepository) -> None:
        self._repository = repository

    def execute(self, task_id: int) -> Task | None:
        return self._repository.get_by_id(task_id)