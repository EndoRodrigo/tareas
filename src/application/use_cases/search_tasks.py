from domain.entities.task import Task
from domain.repositories.task_repository import TaskRepository



from domain.entities.task import Task
from domain.repositories.task_repository import TaskRepository


class SearchTasksUseCase:
    def __init__(self, repository: TaskRepository) -> None:
        self._repository = repository

    def execute(self, query: str) -> list[Task]:
        tasks = self._repository.get_all()
        query = query.strip().lower()

        results: list[Task] = []

        for task in tasks:
            if (
                query in task.title.lower()
                or query in task.description.lower()
            ):
                results.append(task)

        return results



