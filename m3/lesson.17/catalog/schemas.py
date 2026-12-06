from ninja import Schema
from decimal import Decimal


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
