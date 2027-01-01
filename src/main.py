import sqlite3

from application.use_cases.create_task import CreateTaskUseCase
from application.use_cases.delite_task import DeleteTaskUseCase
from application.use_cases.filter_tasks import FilterTasksUseCase
from application.use_cases.get_task_by_id import GetTaskByIdUseCase
from application.use_cases.list_tasks import ListTasksUseCase
from application.use_cases.search_tasks import SearchTasksUseCase
from application.use_cases.update_task import UpdateTaskUseCase
from infrastructure.repositories.in_memory_task_repository import InMemoryTaskRepository
from infrastructure.repositories.sqlite_task_repository import SqliteTaskRepository
from presentation.actions.create_task_action import CreateTaskAction
from presentation.actions.delete_task_action import DeleteTaskAction
from presentation.actions.filter_tasks_action import FilterTasksAction
from presentation.actions.get_task_action import GetTaskAction
from presentation.actions.list_tasks_action import ListTasksAction
from presentation.actions.search_tasks_action import SearchTasksAction
from presentation.actions.update_task_action import UpdateTaskAction
from presentation.console_menu import ConsoleMenu


def main() -> None:

    # Se crea un conecion a la base de datos
    connection = sqlite3.connect("gestor_tareas.db")

    # Creacion de la instancias DB
    # repository = InMemoryTaskRepository()
    repository = SqliteTaskRepository(connection)

    # Creacion de las instancias del caso de uso
    create_task_use_case = CreateTaskUseCase(repository)
    list_tasks_use_case = ListTasksUseCase(repository)
    get_task_use_case = GetTaskByIdUseCase(repository)
    update_task_use_case = UpdateTaskUseCase(repository)
    delete_task_use_case = DeleteTaskUseCase(repository)
    search_task_use_case = SearchTasksUseCase(repository)
    filter_task_use_case = FilterTasksUseCase(repository)

    # Creacion de las instancias del caso de uso
    create_task_action = CreateTaskAction(create_task_use_case)
    list_tasks_action = ListTasksAction(list_tasks_use_case)
    get_task_action = GetTaskAction(get_task_use_case)
    update_task_action = UpdateTaskAction(update_task_use_case)
    delete_task_action = DeleteTaskAction(delete_task_use_case, get_task_use_case)
    search_task_action = SearchTasksAction(search_task_use_case)
    filter_task_action = FilterTasksAction(filter_task_use_case)

    # Ejecucion de la aplicacion
    menu = ConsoleMenu(create_task_action,list_tasks_action, get_task_action, update_task_action, delete_task_action, search_task_action, filter_task_action)
    menu.run()


if __name__ == "__main__":
    main()
