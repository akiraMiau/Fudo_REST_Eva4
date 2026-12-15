from rest_framework import generics, viewsets, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticatedOrReadOnly

from .models import CategoriaMenu, Plato, InfoRestaurante
from .serializers import (
    CategoriaMenuSerializer,
    PlatoSerializer,
    InfoRestauranteSerializer
)


class InfoRestauranteView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        restaurante = InfoRestaurante.objects.first()

        if restaurante is None:
            return Response(
                {'detail': 'No hay información del restaurante'},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = InfoRestauranteSerializer(
            restaurante,
            context={'request': request}
        )

        return Response(serializer.data)


class CategoriaMenuListView(generics.ListAPIView):
    queryset = CategoriaMenu.objects.filter(activa=True)
    serializer_class = CategoriaMenuSerializer
    permission_classes = [AllowAny]


class PlatoViewSet(viewsets.ModelViewSet):
    queryset = Plato.objects.all()
    serializer_class = PlatoSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
