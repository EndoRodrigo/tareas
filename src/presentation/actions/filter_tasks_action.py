from application.use_cases.filter_tasks import FilterTasksUseCase
from domain.enums.priority import Priority
from domain.enums.task_status import TaskStatus


class FilterTasksAction:

    def __init__(self, filter_tasks: FilterTasksUseCase) -> None:
        self._filter_tasks = filter_tasks

    def execute(self) -> None:
        print("\n--- Filtrar tareas ---")

        query = input("Palabras clave (Enter para omitir): ").strip()
        estado = input(
            "Estado (1. Pendiente, 2. En progreso, 3. Completada, Enter para omitir): "
        ).strip()
        prioridad = input(
            "Prioridad (1. Baja, 2. Media, 3. Alta, 4. Crítica, Enter para omitir): "
        ).strip()

        estados = {
            "1": TaskStatus.PENDING,
            "2": TaskStatus.IN_PROGRESS,
            "3": TaskStatus.COMPLETED
        }

        prioridades = {
            "1": Priority.LOW,
            "2": Priority.MEDIUM,
            "3": Priority.HIGH,
            "4": Priority.CRITICAL
        }

        if estado and estado not in estados:
            print(f"Estado incorrecto: {estado}")
            return

        if prioridad and prioridad not in prioridades:
            print(f"Prioridad incorrecta: {prioridad}")
            return

        status = estados.get(estado) if estado else None
        priority = prioridades.get(prioridad) if prioridad else None

        try:
            tasks = self._filter_tasks.execute(
                query=query or None,
                status=status,
                priority=priority
            )

            if not tasks:
                print("\nNo se encontraron tareas con esos criterios.")
                return

            print(f"\nSe encontraron {len(tasks)} tarea(s):")

            for task in tasks:
                print("\n------------------------------")
                print(f"ID: {task.id}")
                print(f"Título: {task.title}")
                print(f"Descripción: {task.description}")
                print(f"Prioridad: {task.priority.value}")
                print(f"Estado: {task.status.value}")

        except Exception as error:
            print(f"\nError al filtrar las tareas: {error}")