from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import (
    InfoRestauranteView,
    CategoriaMenuListView,
    PlatoViewSet
)


router = DefaultRouter()
router.register('platos', PlatoViewSet, basename='plato')


urlpatterns = [
    path('restaurante/', InfoRestauranteView.as_view(), name='restaurante'),
    path('categorias/', CategoriaMenuListView.as_view(), name='categoria-list'),
    path('', include(router.urls)),
]
