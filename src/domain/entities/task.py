import dataclasses
from cmath import isfinite
from dataclasses import field
from datetime import UTC, date, datetime

from domain.enums.priority import Priority
from domain.enums.task_status import TaskStatus
from domain.exceptions.domain_exceptions import InvalidTaskData, InvalidTaskTransition


@dataclasses.dataclass(slots=True, kw_only=True)
class Task:
    """Clase que representa un task."""
    id: int | None = None
    title: str
    description: str = ""
    priority: Priority = Priority.MEDIUM
    status: TaskStatus = TaskStatus.PENDING

    created_at: datetime = field(
        default_factory=lambda: datetime.now(UTC)
    )

    due_date: date | None = None
    estimated_hours: float = 0.0

    tags: set[str] = field(default_factory=set)
    metadata: dict[str, str] = field(default_factory=dict)

    def __post_init__(self) -> None:
        self.validate()


    def validate(self) -> None:
        self._validate_id()
        self._validate_title()
        self._validate_description()
        self._validate_priority()
        self._validate_status()
        self._validate_created_at()
        self._validate_due_date()
        self._validate_estimated_hours()
        self._validate_tags()
        self._validate_metadata()

    def _validate_id(self) -> None:
        if self.id is not None:
            if isinstance(self.id, bool) or not isinstance(self.id, int):
                raise InvalidTaskData("El ID debe ser un entero.")

            if self.id <= 0:
                raise InvalidTaskData("El ID debe ser positivo.")

    def _validate_title(self) -> None:
        if not isinstance(self.title, str):
            raise InvalidTaskData("El título debe ser texto.")

        self.title = self.title.strip()

        if not self.title:
            raise InvalidTaskData("El título es obligatorio.")

        if len(self.title) > 150:
            raise InvalidTaskData(
                "El título no puede superar 150 caracteres."
            )

    def _validate_description(self) -> None:
        if not isinstance(self.description, str):
            raise InvalidTaskData(
                "La descripción debe ser texto."
            )

        if len(self.description) > 2000:
            raise InvalidTaskData(
                "La descripción no puede superar 2000 caracteres."
            )

    def _validate_priority(self) -> None:
        if not isinstance(self.priority, Priority):
            raise InvalidTaskData("La prioridad no es válida.")

    def _validate_status(self) -> None:
        if not isinstance(self.status, TaskStatus):
            raise InvalidTaskData("El estado no es válido.")

    def _validate_created_at(self) -> None:
        if not isinstance(self.created_at, datetime):
            raise InvalidTaskData(
                "La fecha de creación debe ser datetime."
            )

        if (
            self.created_at.tzinfo is None
            or self.created_at.utcoffset() is None
        ):
            raise InvalidTaskData(
                "La fecha de creación debe incluir zona horaria."
            )

    def _validate_due_date(self) -> None:
        if self.due_date is not None:
            if (
                not isinstance(self.due_date, date)
                or isinstance(self.due_date, datetime)
            ):
                raise InvalidTaskData(
                    "La fecha límite debe ser date."
                )

    def _validate_estimated_hours(self) -> None:
        if isinstance(self.estimated_hours, bool):
            raise InvalidTaskData(
                "El tiempo estimado debe ser numérico."
            )

        if not isinstance(self.estimated_hours, (int, float)):
            raise InvalidTaskData(
                "El tiempo estimado debe ser numérico."
            )

        if (
            not isfinite(self.estimated_hours)
            or self.estimated_hours < 0
        ):
            raise InvalidTaskData(
                "El tiempo estimado debe ser finito y no negativo."
            )

        self.estimated_hours = float(self.estimated_hours)

    def _validate_tags(self) -> None:
        if not isinstance(self.tags, set):
            raise InvalidTaskData(
                "Las etiquetas deben almacenarse en un set."
            )

        if not all(
            isinstance(tag, str) and tag.strip()
            for tag in self.tags
        ):
            raise InvalidTaskData(
                "Todas las etiquetas deben ser textos no vacíos."
            )

        self.tags = {tag.strip() for tag in self.tags}

    def _validate_metadata(self) -> None:
        if not isinstance(self.metadata, dict):
            raise InvalidTaskData(
                "Los metadatos deben ser un diccionario."
            )

        if not all(
            isinstance(key, str) and isinstance(value, str)
            for key, value in self.metadata.items()
        ):
            raise InvalidTaskData(
                "Las claves y valores de metadata deben ser textos."
            )


    def start(self) -> None:
        """Inicia una tarea pendiente."""

        if self.status != TaskStatus.PENDING:
            raise InvalidTaskTransition(
                "Solo se pueden iniciar tareas pendientes."
            )

        self.status = TaskStatus.IN_PROGRESS

    def complete(self) -> None:
        """Marca una tarea como completada."""

        if self.status == TaskStatus.COMPLETED:
            raise InvalidTaskTransition(
                "La tarea ya está completada."
            )

        self.status = TaskStatus.COMPLETED

    def reopen(self) -> None:
        """Reabre una tarea completada."""

        if self.status != TaskStatus.COMPLETED:
            raise InvalidTaskTransition(
                "Solo se pueden reabrir tareas completadas."
            )

        self.status = TaskStatus.PENDING

    def add_tag(self, tag: str) -> None:
        """Agrega una etiqueta a la tarea."""

        if not isinstance(tag, str) or not tag.strip():
            raise InvalidTaskData(
                "La etiqueta no puede estar vacía."
            )

        self.tags.add(tag.strip())

    def remove_tag(self, tag: str) -> None:
        """Elimina una etiqueta de la tarea."""

        self.tags.discard(tag.strip())

    def add_tags(self, tags: list[str]) -> None:
        if not isinstance(tags, list) or not tags:
            raise InvalidTaskData("Debe proporcionar etiquetas.")

        normalized_tags = set()

        for tag in tags:
            if not isinstance(tag, str) or not tag.strip():
                raise InvalidTaskData("Etiqueta inválida.")

            normalized_tags.add(tag.strip())

        self.tags.update(normalized_tags)

    def change_priority(self, priority: Priority) -> None:
        if not isinstance(priority, Priority):
            raise InvalidTaskData(
                "La prioridad proporcionada no es válida."
            )

        self.priority = priority

    def update_details(self,title: str,description: str,) -> None:
        self.title = title
        self.description = description
        self.validate()

    def update_title(self, title: str) -> None:
        self.title = title
        self.validate()

    def update_description(self, description: str) -> None:
        self.description = description
        self.validate()