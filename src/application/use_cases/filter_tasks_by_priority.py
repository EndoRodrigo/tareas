from domain.entities.task import Task
from domain.enums.priority import Priority
from domain.exceptions.domain_exceptions import InvalidTaskData
from domain.repositories.task_repository import TaskRepository


class FilterTasksByPriorityUseCase:
    def __init__(self, repository: TaskRepository) -> None:
        self._repository = repository

    def execute(self, priority: Priority) -> list[Task]:
        if not isinstance(priority, Priority):
            raise InvalidTaskData("La prioridad debe ser una instancia de Priority.")

        tasks = self._repository.get_all()

        return [task for task in tasks if task.priority == priority]