from application.use_cases import update_task
from application.use_cases.create_task import CreateTaskUseCase
from application.use_cases.list_tasks import ListTasksUseCase
from application.use_cases.update_task import UpdateTaskUseCase


class ConsoleMenu:

    def __init__(
        self,
        create_task: CreateTaskUseCase,
        list_tasks: ListTasksUseCase
    ) -> None:
        self._create_task = create_task
        self._list_tasks = list_tasks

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
