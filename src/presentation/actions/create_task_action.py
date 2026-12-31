from application.use_cases.create_task import CreateTaskUseCase


class CreateTaskAction:

    def __init__(self, create_task: CreateTaskUseCase) -> None:
        self._create_task = create_task

    def execute(self) -> None:
        print("\n--- CREAR TAREA ---")

        title = input("Título: ").strip()
        description = input("Descripción: ").strip()

        try:
            task = self._create_task.execute(
                title=title,
                description=description
            )

            print("\n¡Tarea creada correctamente!")
            print(f"ID: {task.id}")
            print(f"Título: {task.title}")
            print(f"Descripción: {task.description}")

        except Exception as error:
            print(f"\nError al crear la tarea: {error}")