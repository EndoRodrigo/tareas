from application.use_cases.create_task import CreateTaskUseCase
from infrastructure.repositories.in_memory_task_repository import InMemoryTaskRepository


def test_create_task() -> None:
    repository = InMemoryTaskRepository()
    use_case = CreateTaskUseCase(repository)

    task = use_case.execute(title="Aprender Clean Architecture",description="Construir un proyecto avanzado",)
    assert task.id == 1
    assert task.title == "Aprender Clean Architecture"
    assert task.description == "Construir un proyecto avanzado"