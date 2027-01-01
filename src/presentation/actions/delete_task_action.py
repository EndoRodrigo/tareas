from application.use_cases.delite_task import DeleteTaskUseCase
from application.use_cases.get_task_by_id import GetTaskByIdUseCase


class DeleteTaskAction:

    def __init__(
        self,
        delete_task: DeleteTaskUseCase,
        get_task: GetTaskByIdUseCase
    ) -> None:
        self._delete_task = delete_task
        self._get_task = get_task

    def execute(self) -> None:
        print("\n--- Eliminar tarea ---")


        try:
            task_id = int(input("ID: ").strip())
            get_task = self._get_task.execute(task_id=task_id)

            if get_task is None:
                print(f"No se encontró una tarea con el ID {task_id}.")
                return

            deleted = self._delete_task.execute(task=get_task)

            if deleted:
                print(f"¡Tarea eliminada correctamente con el ID {task_id}!")
            else:
                print("No fue posible eliminar la tarea.")


        except Exception as error:
            print(f"\nError al eliminar la tarea: {error}")