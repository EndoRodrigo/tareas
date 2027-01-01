from application.use_cases.get_task_by_id import GetTaskByIdUseCase


class GetTaskAction:

    def __init__(self, get_task: GetTaskByIdUseCase) -> None:
        self._get_task = get_task


    def execute(self) -> None:
        print("\n--- Consultar una tarea ---")

        try:
            task_id = int(input("Buscar tarea por ID: ").strip())
            task = self._get_task.execute(task_id=task_id)
            if task is not None:
                print("\n¡Consulta exitosa!")
                print(f"ID: {task.id}")
                print(f"Título: {task.title}")
                print(f"Descripción: {task.description}")
                print()
            else:
                print(f"No se encontró ninguna tarea con el ID {task_id}.")

        except Exception as error:
            print(f"\nError al crear la tarea: {error}")