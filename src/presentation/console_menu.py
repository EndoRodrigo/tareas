from presentation.actions.create_task_action import CreateTaskAction
from presentation.actions.delete_task_action import DeleteTaskAction
from presentation.actions.filter_tasks_action import FilterTasksAction
from presentation.actions.get_task_action import GetTaskAction
from presentation.actions.list_tasks_action import ListTasksAction
from presentation.actions.search_tasks_action import SearchTasksAction
from presentation.actions.update_task_action import UpdateTaskAction


class ConsoleMenu:

    def __init__(
        self,
        create_task_action: CreateTaskAction,
        get_tasks_action: ListTasksAction,
        get_task_id_action: GetTaskAction,
        update_task_action: UpdateTaskAction,
        delete_task_action: DeleteTaskAction,
        search_tasks_action: SearchTasksAction,
        filter_tasks_action: FilterTasksAction,
    ) -> None:
        self._create_task_action = create_task_action
        self._get_tasks_action = get_tasks_action
        self._get_task_id_action = get_task_id_action
        self._update_task_action = update_task_action
        self._delete_task_action = delete_task_action
        self._search_tasks_action = search_tasks_action
        self._filter_tasks_action = filter_tasks_action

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
                self._create_task_action.execute()
            case "2":
                self._get_tasks_action.execute()
            case "3":
                self._get_task_id_action.execute()
            case "4":
                self._update_task_action.execute()
            case "5":
                self._delete_task_action.execute()
            case "6":
                self._search_tasks_action.execute()
            case "7":
               self._filter_tasks_action.execute()
            case "8":
                print("¡Gracias por utilizar el Gestor de Tareas!")
                return False
            case _:
                print("Opción inválida. Intenta nuevamente.")

        return True
