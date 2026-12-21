from application.use_cases.list_tasks import ListTasksUseCase
from domain.entities.task import Task
from infrastructure.repositories.in_memory_task_repository import InMemoryTaskRepository


def test_list_tasks() -> None:
    repository = InMemoryTaskRepository()

    repository.save(Task(title="Python"))
    repository.save(Task(title="SQLite"))

    use_case = ListTasksUseCase(repository)

    tasks = use_case.execute()

    assert len(tasks) == 2
    assert tasks[0].title == "Python"
    assert tasks[1].title == "SQLite"