from django.shortcuts import get_object_or_404
from ninja import Router

from .models import Product, Category
from .schemas import ProductOut, CategoryOut


router = Router(tags=["Каталог"])


@router.get(
    "/categories/",
    summary="Получение списка категорий",
    description="Получаем список категорий интернет-магазина электроники",
    tags=["Категории"],
    response=list[CategoryOut],
)
def get_categories(request):
    return Category.objects.all().order_by("id")


@router.get(
    "/products/",
    summary="Получение списка товаров",
    description="Получаем список товаров интернет-магазина электроники",
    tags=["Товары"],
    response=list[ProductOut],
)
def get_products(request):
    return Product.objects.filter(is_active=True).order_by("id")


@router.get(
    "/products/{product_id}",
    response=ProductOut,
    tags=["Товары"],
    summary="Получение товара по id",
    description="Получаем товар интернет-магазина электроники по id",
)
def get_product(request, product_id: int):
    product = get_object_or_404(Product, pk=product_id, is_active=True)
    return product