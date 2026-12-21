from application.use_cases.create_task import CreateTaskUseCase
from infrastructure.repositories.in_memory_task_repository import InMemoryTaskRepository


def test_create_task() -> None:
    repository = InMemoryTaskRepository()
    use_case = CreateTaskUseCase(repository)

    task = use_case.execute(title="Aprender",description="Construir",)
    assert task.id == 1
    assert task.title == "Aprender"
    assert task.description == "Construir"