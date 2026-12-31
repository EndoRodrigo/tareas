from application.use_cases.get_task_by_id import GetTaskByIdUseCase


class GetTaskAction:

    def __init__(self, get_task: GetTaskByIdUseCase) -> None:
        self._get_task = get_task


    def execute(self) -> None:
        print("\n--- Consultar una tarea ---")

        try:

            id = int(input("Buscar tarea por id: ").strip())
            task = self._get_task.execute(task_id=id)
            print("\n¡Consulta exitosa!")
            print(f"ID: {task.id}")
            print(f"Título: {task.title}")
            print(f"Descripción: {task.description}")
            print()

        except Exception as error:
            print(f"\nError al crear la tarea: {error}")