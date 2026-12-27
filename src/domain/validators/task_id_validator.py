from domain.exceptions.domain_exceptions import InvalidTaskData


def _validate_task_id(task_id: int) -> None:
    if isinstance(task_id, bool) or not isinstance(task_id, int):
        raise InvalidTaskData("El ID debe ser un entero.")

    if task_id <= 0:
        raise InvalidTaskData("El ID debe ser positivo.")