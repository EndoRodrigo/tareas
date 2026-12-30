
from domain.entities.task import Task
from domain.enums.priority import Priority
from domain.enums.task_status import TaskStatus
from domain.repositories.task_repository import TaskRepository

from application.use_cases.search_tasks import SearchTasksUseCase
from application.use_cases.filter_tasks_by_priority import FilterTasksByPriorityUseCase
from application.use_cases.filter_tasks_by_status import FilterTasksByStatusUseCase


class FilterTasksUseCase:
    def __init__(self, repository: TaskRepository) -> None:
        self._repository = repository
        self._search = SearchTasksUseCase(repository)
        self._filter_priority = FilterTasksByPriorityUseCase(repository)
        self._filter_status = FilterTasksByStatusUseCase(repository)

    def execute(
        self,
        query: str | None = None,
        status: TaskStatus | None = None,
        priority: Priority | None = None
    ) -> list[Task]:

        filter_ids = []

        if query is not None and query.strip():
            search_tasks = self._search.execute(query)
            ids_search = {task.id for task in search_tasks}
            filter_ids.append(ids_search)

        if status is not None:
            status_tasks = self._filter_status.execute(status)
            ids_status = {task.id for task in status_tasks}
            filter_ids.append(ids_status)

        if priority is not None:
            priority_tasks = self._filter_priority.execute(priority)
            ids_priority = {task.id for task in priority_tasks}
            filter_ids.append(ids_priority)

        if not filter_ids:
            return self._repository.get_all()

        result_ids = set.intersection(*filter_ids)

        tasks = self._repository.get_all()

        result_tasks = [
            task for task in tasks
            if task.id in result_ids
        ]

        return result_tasks
