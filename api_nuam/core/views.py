from rest_framework import viewsets
from .models import (
    CalificacionesTributarias, CargasMasivas,
    ErroresCarga, InstrumentosNoInscritos, Usuarios
)
from .serializers import (
    CalificacionesTributariasSerializer, CargasMasivasSerializer,
    ErroresCargaSerializer, InstrumentosNoInscritosSerializer,
    UsuariosSerializer
)


class CalificacionesTributariasViewSet(viewsets.ModelViewSet):
    queryset = CalificacionesTributarias.objects.all()
    serializer_class = CalificacionesTributariasSerializer


class CargasMasivasViewSet(viewsets.ModelViewSet):
    queryset = CargasMasivas.objects.all()
    serializer_class = CargasMasivasSerializer


class ErroresCargaViewSet(viewsets.ModelViewSet):
    queryset = ErroresCarga.objects.all()
    serializer_class = ErroresCargaSerializer


class InstrumentosNoInscritosViewSet(viewsets.ModelViewSet):
    queryset = InstrumentosNoInscritos.objects.all()
    serializer_class = InstrumentosNoInscritosSerializer


class UsuariosViewSet(viewsets.ModelViewSet):
    queryset = Usuarios.objects.all()
    serializer_class = UsuariosSerializer
