from ninja import NinjaAPI


api = NinjaAPI()


@api.get("/health/")
def health_check(request):
    return {
        "status": "ok",
        "service": "shop_api"
    }