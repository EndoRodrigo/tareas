from application.use_cases.filter_tasks import FilterTasksUseCase
from domain.entities.task import Task
from domain.enums.priority import Priority
from domain.enums.task_status import TaskStatus


def test_filter_task(repository):
    repository.save(Task(title="Aprender Python", priority= Priority.HIGH))
    repository.save(Task(title="Aprender Java", priority= Priority.HIGH))
    repository.save(Task(title="Aprender JS", priority= Priority.HIGH))

    use_case = FilterTasksUseCase(repository)
    task = use_case.execute(query="Python", priority= Priority.HIGH)

    assert len(task) == 1
    assert task[0].title == "Aprender Python"
    assert task[0].priority == Priority.HIGH