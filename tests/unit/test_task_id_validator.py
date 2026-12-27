import pytest

from domain.exceptions.domain_exceptions import InvalidTaskData
from domain.validators.task_id_validator import validate_task_id


def test_validate_task_id_accepts_positive_integer():
    result = validate_task_id(10)
    assert result is None


def test_validate_task_id_rejects_negative_integer():
    with pytest.raises(InvalidTaskData):
        validate_task_id(-5)


def test_validate_task_id_rejects_zero():
    with pytest.raises(InvalidTaskData):
        validate_task_id(0)


def test_validate_task_id_rejects_boolean():
    with pytest.raises(InvalidTaskData):
        validate_task_id(True)


def test_validate_task_id_rejects_string():
    with pytest.raises(InvalidTaskData):
        validate_task_id("Hola")


def test_validate_task_id_rejects_float():
    with pytest.raises(InvalidTaskData):
        validate_task_id(10.54)