import pytest

from domain.entities.task import Task
from domain.enums.priority import Priority
from domain.enums.task_status import TaskStatus
from domain.exceptions.domain_exceptions import InvalidTaskData, InvalidTaskTransition


def test_create_task_successfully() -> None:
    task = Task(
        title="Aprender Python",
        description="Estudiar Clean Architecture",
        priority=Priority.HIGH,
    )

    assert task.title == "Aprender Python"
    assert task.priority == Priority.HIGH
    assert task.status == TaskStatus.PENDING
    assert task.id is None


def test_task_title_is_required() -> None:
    with pytest.raises(InvalidTaskData):
        Task(title="   ")


def test_task_estimated_hours_cannot_be_negative() -> None:
    with pytest.raises(InvalidTaskData):
        Task(
            title="Aprender Python",
            estimated_hours=-2.0,
        )


def test_start_task() -> None:
    task = Task(title="Aprender Python")

    task.start()

    assert task.status == TaskStatus.IN_PROGRESS


def test_complete_task() -> None:
    task = Task(title="Aprender Python")

    task.complete()

    assert task.status == TaskStatus.COMPLETED


def test_cannot_start_completed_task() -> None:
    task = Task(title="Aprender Python")

    task.complete()

    with pytest.raises(InvalidTaskTransition):
        task.start()


def test_reopen_completed_task() -> None:
    task = Task(title="Aprender Python")

    task.complete()
    task.reopen()

    assert task.status == TaskStatus.PENDING


def test_tags_are_independent_between_tasks() -> None:
    first = Task(title="Primera tarea")
    second = Task(title="Segunda tarea")

    first.add_tag("Python")

    assert "Python" in first.tags
    assert "Python" not in second.tags

def test_add_multiple_tags() -> None:
    task = Task(title="Primera tarea")
    task.add_tags(["Python", "Java", "SQL"])
    assert task.tags == {"Python", "Java", "SQL"}


def test_add_tags_without_duplicates() -> None:
    task = Task(title="Primera tarea")
    task.add_tags(["Python", "Java"])
    task.add_tags(["Python", "SQL"])
    assert task.tags == {"Python", "Java", "SQL"}


def test_add_tags_normalizes_whitespace() -> None:
    task = Task(title="Primera tarea")
    task.add_tags([" Python ", " Java "])
    assert task.tags == {"Python", "Java"}


def test_add_tags_rejects_invalid_input() -> None:
    task = Task(title="Primera tarea")
    with pytest.raises(InvalidTaskData):
        task.add_tags(["Python", "", "Java"])
    assert task.tags == set()


def test_update_priority() -> None:
    task = Task(title="Primera tarea")
    task.change_priority(Priority.HIGH)
    assert task.priority == Priority.HIGH


def test_update_priority_invalid() -> None:
    task = Task(title="Primera tarea")
    with pytest.raises(InvalidTaskData):
        task.change_priority("Urgente")