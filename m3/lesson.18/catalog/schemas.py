from ninja import Schema
from decimal import Decimal
from pydantic import Field, field_validator


class CategoryOut(Schema):
    """Category output schema"""
    id: int
    name: str


class ProductOut(Schema):
    """Product output schema"""
    id: int
    name: str
    description: str
    price: Decimal
    stock: int
    is_active: bool
    # category: CategoryOut


class ProductIn(Schema):
    name: str = Field(
        min_length=2,
        max_length=200
    )
    description: str = ""
    price: Decimal = Field(
        ge=Decimal("0.01"),
        max_digits=10,
        decimal_places=2
    )
    stock: int = Field(
        default=0,
        ge=0,
        le=1_000_000_000,
    )
    is_active: bool = True
    category_id: int = Field(
        gt=0,
    )

    @field_validator("name", mode="before")
    @classmethod
    def validate_name(cls, value):
        if not isinstance(value, str):
            return value

        value = value.strip()

        if not value:
            raise ValueError("Name cannot be empty")

        return value

    @field_validator("*", mode="before")
    @classmethod
    def validate_not_null(cls, value):
        if value is None:
            raise ValueError("Value cannot be null")
        return value