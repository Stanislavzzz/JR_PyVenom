from django.shortcuts import get_object_or_404
from ninja import Router, Status, PatchDict, Query
from ninja.security import django_auth_superuser
from decimal import Decimal
from django.db.models import Q

from .models import Product, Category
from .schemas import ProductIn, ProductOut, CategoryOut, ProductFilter


router = Router(tags=["Каталог"])


@router.get(
    "/categories/",
    summary="Получение списка категорий",
    description="Получаем список категорий интернет-магазина электроники",
    tags=["Категории"],
    response=list[CategoryOut],
    auth=None,
)
def get_categories(request):
    return Category.objects.all().order_by("id")


# @router.get(
#     "/products/",
#     summary="Получение списка товаров",
#     description="Получаем список товаров интернет-магазина электроники",
#     tags=["Товары"],
#     response=list[ProductOut],
#     auth=None,
# )
# def get_products(
#     request,
#     category_id: int | None = None,
#     min_price: Decimal | None = None,
#     max_price: Decimal | None = None,
#     is_stock: bool | None = None,
#     search: str | None = None,
# ):
#     products = Product.objects.filter(is_active=True).order_by("id")
#
#     if category_id is not None:
#         products = products.filter(category_id=category_id)
#
#     if min_price is not None:
#         products = products.filter(price__gte=min_price)
#
#     if max_price is not None:
#         products = products.filter(price__lte=max_price)
#
#     if is_stock is not None:
#         products = products.filter(stock__gt=0) if is_stock else products.filter(stock=0)
#
#     if search is not None:
#         search = search.strip()
#
#     if search:
#         products = products.filter(
#             Q(name__icontains=search) | Q(description__icontains=search)
#         )
#
#     return products.order_by("id")

@router.get(
    "/products/",
    summary="Получение списка товаров",
    description="Получаем список товаров интернет-магазина электроники",
    tags=["Товары"],
    response=list[ProductOut],
    auth=None,
)
def get_products(
    request,
    filters: Query[ProductFilter]
):
    products = Product.objects.filter(is_active=True)

    products = filters.filter(products)

    return products.order_by("id")


@router.get(
    "/products/{product_id}/",
    response=ProductOut,
    tags=["Товары"],
    summary="Получение товара по id",
    description="Получаем товар интернет-магазина электроники по id",
    auth=None,
)
def get_product(request, product_id: int):
    product = get_object_or_404(Product, pk=product_id, is_active=True)
    return product


@router.post(
    "/products/",
    summary="Создание товара",
    description="Создаем товар интернет-магазина электроники",
    tags=["Товары"],
    response={201: ProductOut},
    # auth=django_auth_superuser,
)
def create_products(request, payload: ProductIn):
    get_object_or_404(Category, pk=payload.category_id)
    data = payload.model_dump()
    product = Product.objects.create(**data)
    return Status(201, product)


@router.put(
    "/products/{product_id}/",
    response=ProductOut,
    # auth=django_auth_superuser,
)
def update_product(request, product_id: int, payload: ProductIn):
    product = get_object_or_404(Product, pk=product_id)
    get_object_or_404(Category, pk=payload.category_id)
    data = payload.model_dump()

    for key, value in data.items():
        setattr(product, key, value)
    product.save()
    return product


@router.patch(
    "/products/{product_id}/",
    response=ProductOut,
    # auth=django_auth_superuser,
)
def patch_product(request, product_id: int, payload: PatchDict[ProductIn]):
    product = get_object_or_404(Product, pk=product_id)

    if "category_id" in payload:
        get_object_or_404(Category, pk=payload.get("category_id"))

    if not payload:
        return product

    for key, value in payload.items():
        setattr(product, key, value)
    product.save(update_fields=list(payload))

    return product


@router.delete(
    "/products/{product_id}/",
    response={204: None},
    # auth=django_auth_superuser
)
def delete_product(request, product_id: int):
    product = get_object_or_404(Product, pk=product_id)

    product.delete()

    return Status(204, None)