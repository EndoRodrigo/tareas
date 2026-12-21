from abc import ABC, abstractmethod

from domain.entities.task import Task


class TaskRepository(ABC):
    """Contrato para la persistencia de tareas."""

    @abstractmethod
    def save(self, task: Task) -> Task:
        """Guarda una tarea y devuelve la tarea persistida."""
        raise NotImplementedError

    @abstractmethod
    def get_by_id(self, task_id: int) -> Task | None:
        """Busca una tarea por su identificador."""
        raise NotImplementedError

    @abstractmethod
    def get_all(self) -> list[Task]:
        """Obtiene todas las tareas."""
        raise NotImplementedError

    @abstractmethod
    def delete(self, task_id: int) -> bool:
        """Elimina una tarea y devuelve si se realizó la operación."""
        raise NotImplementedError
