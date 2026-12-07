import pytest
from uuid import uuid4
from pydantic import ValidationError

from app.models.user import User
from app.models.calculation import Calculation
from app.schemas.calculation import CalculationBase


@pytest.mark.parametrize("operation,inputs,expected", [
    ("exponentiation", [2, 3], 8),
    ("exponentiation", [2, -2], 0.25),
    ("modulus", [10, 3], 1),
    ("modulus", [-10, 3], 2),
])
def test_advanced_calculation(operation, inputs, expected):
    schema = CalculationBase(type=operation, inputs=inputs)

    calculation = Calculation.create(
        calculation_type=schema.type.value,
        user_id=uuid4(),
        inputs=schema.inputs,
    )

    assert calculation.get_result() == pytest.approx(expected)


@pytest.mark.parametrize("operation,inputs", [
    ("modulus", [10, 0]),
    ("modulus", [10, 3, 2]),
    ("exponentiation", [-2, 0.5]),
    ("exponentiation", [10, 1000]),
    ("exponentiation", [2, 3, 4]),
    ("exponentiation", [0, -1]),
])
def test_invalid_advanced_schema(operation, inputs):
    with pytest.raises(ValidationError):
        CalculationBase(type=operation, inputs=inputs)


@pytest.mark.parametrize("operation,inputs", [
    ("modulus", [10, 0]),
    ("modulus", [10, 3, 2]),
    ("exponentiation", [2, 3, 4]),
    ("exponentiation", [10, 1000]),
])
def test_invalid_advanced_model(operation, inputs):
    with pytest.raises(ValueError):
        calculation = Calculation.create(
            calculation_type=operation,
            user_id=uuid4(),
            inputs=inputs,
        )
        calculation.get_result()
