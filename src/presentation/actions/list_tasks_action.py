from application.use_cases.list_tasks import ListTasksUseCase


class ListTasksAction:

    def __init__(self, list_tasks: ListTasksUseCase) -> None:
        self._list_tasks = list_tasks

    def execute(self) -> None:
        print("\n--- Consultar tareas ---")

        try:
            tasks = self._list_tasks.execute()
            print("\n¡Consulta exitosa!")
            for task in tasks:
                print(f"ID: {task.id}")
                print(f"Título: {task.title}")
                print(f"Descripción: {task.description}")
                print()

        except Exception as error:
            print(f"\nError al crear la tarea: {error}")
