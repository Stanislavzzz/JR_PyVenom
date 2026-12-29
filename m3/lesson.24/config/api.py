from ninja import NinjaAPI
from ninja.security import django_auth_superuser

from catalog.api import router as catalog_router


api = NinjaAPI(
    title="Shop API",
    version="1.7.3",
    description="API интернет-магазин электроники",
    # docs=Redoc(),
    auth=django_auth_superuser,
)


@api.get(
    "/health/",
    summary="Проверка работоспособности API",
    description="Проверяем, что работает API интернет-магазина электроники",
    tags=["Служебные операции"],
)
def health_check(request):
    return {
        "status": "ok",
        "service": "shop_api"
    }


api.add_router("/", catalog_router)
