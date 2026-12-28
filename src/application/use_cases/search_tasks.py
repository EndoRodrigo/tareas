from domain.entities.task import Task
from domain.repositories.task_repository import TaskRepository



class SearchTasksUseCase:
    def __init__(self, repository: TaskRepository) -> None:
        self._repository = repository


    def execute(self, query: str) -> list[Task]:
        getTask = self._repository.get_all()
        query = query.strip().lower()
        listTasks = []
        for task in getTask:
            if query in task.title.lower() or query in task.description.lower():
                listTasks.append(task)
        return listTasks



