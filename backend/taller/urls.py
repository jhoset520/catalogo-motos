from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ClienteViewSet, MotoViewSet, RepuestoViewSet

router = DefaultRouter()
router.register(r"clientes", ClienteViewSet)
router.register(r"motos", MotoViewSet)
router.register(r"repuestos", RepuestoViewSet)

urlpatterns = [
    path("", include(router.urls)),
]