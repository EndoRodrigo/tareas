
from application.use_cases.create_task import CreateTaskUseCase
from infrastructure.repositories.in_memory_task_repository import InMemoryTaskRepository
from presentation.actions.create_task_action import CreateTaskAction
from presentation.console_menu import ConsoleMenu


def main() -> None:
    repository = InMemoryTaskRepository()
    create_task_use_case = CreateTaskUseCase(repository)
    create_task_action = CreateTaskAction(create_task_use_case)
    menu = ConsoleMenu(create_task_action)
    menu.run()


if __name__ == "__main__":
    main()
