from application.use_cases import update_task
from application.use_cases.create_task import CreateTaskUseCase
from application.use_cases.delite_task import DeleteTaskUseCase
from application.use_cases.filter_tasks import FilterTasksUseCase
from application.use_cases.filter_tasks_by_priority import FilterTasksByPriorityUseCase
from application.use_cases.filter_tasks_by_status import FilterTasksByStatusUseCase
from application.use_cases.get_task_by_id import GetTaskByIdUseCase
from application.use_cases.list_tasks import ListTasksUseCase
from application.use_cases.search_tasks import SearchTasksUseCase
from application.use_cases.update_task import UpdateTaskUseCase


class ConsoleMenu:

    def __init__(
        self,
        create_task: CreateTaskUseCase,
        list_tasks: ListTasksUseCase,
        get_task_by_id: GetTaskByIdUseCase,
        update_task: UpdateTaskUseCase,
        delete_task: DeleteTaskUseCase,
        search_tasks: SearchTasksUseCase,
        filter_by_priority: FilterTasksByPriorityUseCase,
        filter_by_status: FilterTasksByStatusUseCase,
        filter_tasks: FilterTasksUseCase,
    ) -> None:
        self._create_task = create_task
        self._list_tasks = list_tasks
        self._get_task_by_id = get_task_by_id
        self._update_task = update_task
        self._delete_task = delete_task
        self._search_task = search_tasks
        self._filter_by_priority = filter_by_priority
        self._filter_by_status = filter_by_status
        self._filter_tasks = filter_tasks


    def run(self) -> None:
        running = True

        while running:
            self._show_menu()

            option = input("\nSelecciona una opción: ").strip()
            running = self._handle_option(option)

    def _show_menu(self) -> None:
        print("\n" + "=" * 40)
        print("          GESTOR DE TAREAS")
        print("=" * 40)
        print("1. Crear tarea")
        print("2. Listar todas las tareas")
        print("3. Consultar tarea por ID")
        print("4. Actualizar tarea")
        print("5. Eliminar tarea")
        print("6. Buscar tareas")
        print("7. Filtrar tareas")
        print("8. Salir")
        print("=" * 40)

    def _handle_option(self, option: str) -> bool:
        match option:
            case "1":
                print("Crear tarea")
            case "2":
                print("Listar tareas")
            case "3":
                print("Consultar tarea")
            case "4":
                print("Actualizar tarea")
            case "5":
                print("Eliminar tarea")
            case "6":
                print("Buscar tareas")
            case "7":
                print("Filtrar tareas")
            case "8":
                print("¡Gracias por utilizar el Gestor de Tareas!")
                return False
            case _:
                print("Opción inválida. Intenta nuevamente.")

        return True
