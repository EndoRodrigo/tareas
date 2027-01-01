from application.use_cases.search_tasks import SearchTasksUseCase


class SearchTasksAction:

    def __init__(self, search_tasks: SearchTasksUseCase) -> None:
        self._search_tasks = search_tasks

    def execute(self):
        print("\n--- Buscar tareas ---")

        query = input("Palabras clave: ").strip()

        try:
            tasks = self._search_tasks.execute(query=query)

            if not tasks:
                print(f"No se encontraron tareas.")
                return

            print(f"\nSe encontraron {len(tasks)} tareas:")
            for task in tasks:
                print("\n¡Tareas encontradas!")
                print(f"ID: {task.id}")
                print(f"Título: {task.title}")
                print(f"Descripción: {task.description}")
                print(f"Prioridad: {task.priority.value}")
                print(f"Estado: {task.status.value}")



        except Exception as error:
            print(f"\nError al crear la tarea: {error}")