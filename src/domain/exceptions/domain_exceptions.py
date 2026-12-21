
class DomainException(Exception):
    """Excepción base del dominio."""


class InvalidTaskData(DomainException):
    """Los datos de la tarea no cumplen las reglas."""


class InvalidTaskTransition(DomainException):
    """La transición de estado no está permitida."""
