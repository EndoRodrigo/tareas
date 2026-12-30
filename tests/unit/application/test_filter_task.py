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

def test_filter_tasks_by_query_and_status(repository):
    repository.save(Task(title="Aprender Python", status=TaskStatus.IN_PROGRESS))
    repository.save(Task(title="Aprender Java", status=TaskStatus.PENDING))
    repository.save(Task(title="Aprender Python avanzado", status=TaskStatus.PENDING))
    use_case = FilterTasksUseCase(repository)
    tasks = use_case.execute(query="Python", status=TaskStatus.PENDING)
    assert len(tasks) == 1
    assert tasks[0].title == "Aprender Python avanzado"
    assert tasks[0].status == TaskStatus.PENDING

def test_filter_tasks_by_priority_and_status(repository):
    repository.save(Task(title="Aprender Python",priority= Priority.HIGH ,status=TaskStatus.PENDING))
    repository.save(Task(title="Aprender Java",priority= Priority.HIGH ,status=TaskStatus.PENDING))
    repository.save(Task(title="Aprender Javascript",priority= Priority.LOW ,status=TaskStatus.COMPLETED))
    repository.save(Task(title="Aprender sql", priority= Priority.HIGH,status=TaskStatus.PENDING))
    use_case = FilterTasksUseCase(repository)
    tasks = use_case.execute(priority=Priority.HIGH,status=TaskStatus.PENDING)
    assert len(tasks) == 3
    assert tasks[0].priority == Priority.HIGH
    assert tasks[0].status == TaskStatus.PENDING
    assert tasks[1].priority == Priority.HIGH
    assert tasks[1].status == TaskStatus.PENDING
    assert tasks[2].priority == Priority.HIGH
    assert tasks[2].status == TaskStatus.PENDING
    assert [task.title for task in tasks] == [
        "Aprender Python",
        "Aprender Java",
        "Aprender sql"
    ]

def test_filter_tasks_by_all_criteria(repository):
    repository.save(Task(title="Aprender Python", priority=Priority.HIGH, status=TaskStatus.PENDING))
    repository.save(Task(title="Aprender Java", priority=Priority.CRITICAL, status=TaskStatus.PENDING))
    repository.save(Task(title="Aprender Javascript",priority=Priority.LOW,status=TaskStatus.COMPLETED))
    repository.save(Task(title="Aprender sql + Python", priority=Priority.LOW, status=TaskStatus.PENDING))
    repository.save(Task(title="Aprender sql avanzado + Python",priority=Priority.HIGH,status=TaskStatus.PENDING))
    use_case = FilterTasksUseCase(repository)
    tasks = use_case.execute(query="Python",priority= Priority.HIGH,status=TaskStatus.PENDING)
    assert len(tasks) == 2
    assert [task.title for task in tasks] == ["Aprender Python","Aprender sql avanzado + Python"]
    assert [task.priority for task in tasks] == [Priority.HIGH,Priority.HIGH]
    assert [task.status for task in tasks] == [TaskStatus.PENDING,TaskStatus.PENDING]

def test_filter_tasks_only_by_query(repository):
    repository.save(Task(title="Aprender Python 2027", priority=Priority.HIGH, status=TaskStatus.PENDING))
    repository.save(Task(title="Aprender Java 2027", priority=Priority.CRITICAL, status=TaskStatus.PENDING))
    repository.save(Task(title="Aprender Javascript 2026",priority=Priority.LOW,status=TaskStatus.COMPLETED))
    repository.save(Task(title="Aprender sql + Python 1997", priority=Priority.LOW, status=TaskStatus.PENDING))
    repository.save(Task(title="Aprender sql avanzado + Python 2202",priority=Priority.HIGH,status=TaskStatus.PENDING))
    use_case = FilterTasksUseCase(repository)
    tasks = use_case.execute(query="Python")
    assert len(tasks) == 3
    assert [task.title for task in tasks] == ["Aprender Python 2027","Aprender sql + Python 1997","Aprender sql avanzado + Python 2202"]

def test_filter_tasks_only_by_priority(repository):
    repository.save(
        Task(
            title="Aprender Python 2027",
            priority=Priority.HIGH,
            status=TaskStatus.PENDING
        )
    )
    repository.save(
        Task(
            title="Aprender Java 2027",
            priority=Priority.CRITICAL,
            status=TaskStatus.PENDING
        )
    )
    repository.save(
        Task(
            title="Aprender Javascript 2026",
            priority=Priority.LOW,
            status=TaskStatus.COMPLETED
        )
    )
    repository.save(
        Task(
            title="Aprender sql + Python 1997",
            priority=Priority.LOW,
            status=TaskStatus.PENDING
        )
    )
    repository.save(
        Task(
            title="Aprender sql avanzado + Python 2202",
            priority=Priority.HIGH,
            status=TaskStatus.PENDING
        )
    )
    use_case = FilterTasksUseCase(repository)
    tasks = use_case.execute(priority=Priority.HIGH)
    assert len(tasks) == 2
    assert [task.priority for task in tasks] == [Priority.HIGH,Priority.HIGH]

def test_filter_tasks_only_by_status(repository):
    repository.save(
        Task(
            title="Aprender Python 2027",
            priority=Priority.HIGH,
            status=TaskStatus.PENDING
        )
    )
    repository.save(
        Task(
            title="Aprender Java 2027",
            priority=Priority.CRITICAL,
            status=TaskStatus.PENDING
        )
    )
    repository.save(
        Task(
            title="Aprender Javascript 2026",
            priority=Priority.LOW,
            status=TaskStatus.IN_PROGRESS
        )
    )
    repository.save(
        Task(
            title="Aprender sql + Python 1997",
            priority=Priority.LOW,
            status=TaskStatus.PENDING
        )
    )
    repository.save(
        Task(
            title="Aprender sql avanzado + Python 2202",
            priority=Priority.HIGH,
            status=TaskStatus.PENDING
        )
    )
    use_case = FilterTasksUseCase(repository)
    tasks = use_case.execute(status=TaskStatus.IN_PROGRESS)
    assert len(tasks) == 1
    assert tasks[0].title == "Aprender Javascript 2026"
    assert tasks[0].status == TaskStatus.IN_PROGRESS
    assert tasks[0].priority == Priority.LOW

def test_filter_tasks_without_filters_returns_all(repository):
    repository.save(
        Task(
            title="Aprender Python 2027",
            priority=Priority.HIGH,
            status=TaskStatus.PENDING
        )
    )
    repository.save(
        Task(
            title="Aprender Java 2027",
            priority=Priority.CRITICAL,
            status=TaskStatus.PENDING
        )
    )
    repository.save(
        Task(
            title="Aprender Javascript 2026",
            priority=Priority.LOW,
            status=TaskStatus.IN_PROGRESS
        )
    )
    repository.save(
        Task(
            title="Aprender sql + Python 1997",
            priority=Priority.LOW,
            status=TaskStatus.PENDING
        )
    )
    repository.save(
        Task(
            title="Aprender sql avanzado + Python 2202",
            priority=Priority.HIGH,
            status=TaskStatus.PENDING
        )
    )
    use_case = FilterTasksUseCase(repository)
    tasks = use_case.execute()
    assert len(tasks) == 5
    assert [task.title for task in tasks] == [
        "Aprender Python 2027",
        "Aprender Java 2027",
        "Aprender Javascript 2026",
        "Aprender sql + Python 1997",
        "Aprender sql avanzado + Python 2202"
    ]

def test_filter_tasks_with_empty_repository_returns_empty_list(repository):
    use_case = FilterTasksUseCase(repository)

    tasks = use_case.execute(
        query="Python",
        priority=Priority.HIGH,
        status=TaskStatus.PENDING
    )

    assert tasks == []