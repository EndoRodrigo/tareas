from domain.entities.task import Task
from domain.enums.task_status import TaskStatus
from domain.exceptions.domain_exceptions import InvalidTaskData
from domain.repositories.task_repository import TaskRepository


class FilterTasksByStatusUseCase:
    def __init__(self, repository: TaskRepository) -> None:
        self._repository = repository

    def execute(self, status: TaskStatus) -> list[Task]:
        if not isinstance(status, TaskStatus):
            raise InvalidTaskData("El status no es instancia de TaskStatus")

        tasks = self._repository.get_all()

        return [task for task in tasks if task.status == status]