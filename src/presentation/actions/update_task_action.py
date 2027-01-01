from application.use_cases.update_task import UpdateTaskUseCase


class UpdateTaskAction:

    def __init__(self, update_task: UpdateTaskUseCase) -> None:
        self._update_task = update_task

    def execute(self) -> None:
        print("\n--- Actualizar una tarea ---")

        try:
            task_id = int(input("ID: ").strip())
            task_title = input("Titulo: ").strip()
            task_description = input("Description: ").strip()
            task = self._update_task.execute(task_id=task_id, title=task_title, description=task_description)
            if task is not None:
                print(f"Tarea actualizada")
                print(f"ID: {task_id}")
                print(f"Título: {task.title}")
                print(f"Descripción: {task.description}")
                print()

            else:
                print(f"No se encontró ninguna tarea con el ID {task_id}.")

        except Exception as error:
            print(f"\nError al actualizar la tarea: {error}")