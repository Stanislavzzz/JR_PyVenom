from django.shortcuts import get_object_or_404
from ninja import Router, Status, PatchDict

from .models import Product, Category
from .schemas import ProductIn, ProductOut, CategoryOut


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
    "/products/{product_id}/",
    response=ProductOut,
    tags=["Товары"],
    summary="Получение товара по id",
    description="Получаем товар интернет-магазина электроники по id",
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
)
def create_products(request, payload: ProductIn):
    get_object_or_404(Category, pk=payload.category_id)
    data = payload.model_dump()
    product = Product.objects.create(**data)
    return Status(201, product)


@router.put("/products/{product_id}/", response=ProductOut)
def update_product(request, product_id: int, payload: ProductIn):
    product = get_object_or_404(Product, pk=product_id)
    get_object_or_404(Category, pk=payload.category_id)
    data = payload.model_dump()

    for key, value in data.items():
        setattr(product, key, value)
    product.save()
    return product


@router.patch("/products/{product_id}/", response=ProductOut)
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