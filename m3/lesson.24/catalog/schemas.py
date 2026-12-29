from ninja import Schema, ModelSchema, FilterSchema, FilterLookup
from decimal import Decimal
from pydantic import Field, field_validator, model_validator
from typing import Self, Annotated
from django.db.models import Q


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


class ProductFilter(FilterSchema):
    category_id: int | None = Field(gt=0, default=None)

    min_price: Annotated[
        Decimal | None,
        FilterLookup("price__gte"),
    ] = Field(default=None, ge=0)

    max_price: Annotated[
        Decimal | None,
        FilterLookup("price__lte"),
    ] = Field(default=None, ge=0)

    in_stock: bool | None = None

    search: Annotated[
        str | None,
        FilterLookup(["name__icontains", "description__icontains"]),
        # FilterLookup("description__icontains"),
    ] = None

    @field_validator("search")
    @classmethod
    def normalize_search(cls, value: str | None) -> str | None:
        if value is None:
            return None
        return value.strip() or None


    @model_validator(mode="after")
    def validate_price_range(self) -> Self:
        if (
            self.min_price is not None
            and self.max_price is not None
            and self.min_price > self.max_price
        ):
            raise ValueError("Min price cannot be greater than max price")
        return self

    def filter_in_stock(self, value: bool | None) -> Q:
        if value is True:
            return Q(stock__gt=0)
        if value is False:
            return Q(stock=0)
        return Q()