from rest_framework import viewsets, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Count, Max, Q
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
    
    # ✅ AGREGAR BÚSQUEDA Y FILTROS
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['instrumento', 'tipo_calificacion', 'estado', 'usuario_responsable']
    ordering_fields = ['id_calificacion', 'fecha_registro', 'monto_original']
    ordering = ['-fecha_registro']  # Orden por defecto (más recientes primero)

    @action(detail=False, methods=['get'])
    def dashboard_stats(self, request):
        """
        Endpoint optimizado que devuelve solo las estadísticas necesarias
        sin enviar todos los registros
        URL: /api/calificaciones/dashboard_stats/
        """
        # Contar por estados
        stats = CalificacionesTributarias.objects.aggregate(
            total=Count('id_calificacion'),
            activas=Count('id_calificacion', filter=Q(estado='Activa')),
            pendientes=Count('id_calificacion', filter=Q(estado='Pendiente')),
            inactivas=Count('id_calificacion', filter=Q(estado='Inactiva')),
            rechazadas=Count('id_calificacion', filter=Q(estado='Rechazada')),
            ultima_fecha=Max('fecha_registro')
        )

        # Últimas 5 calificaciones para actividad reciente
        recientes = CalificacionesTributarias.objects.order_by('-fecha_registro')[:5].values(
            'id_calificacion',
            'instrumento',
            'tipo_calificacion',
            'usuario_responsable',
            'fecha_registro'
        )

        return Response({
            'stats': {
                'total': stats['total'],
                'activas': stats['activas'],
                'pendientes': stats['pendientes'],
                'distribucion': {
                    'activas': stats['activas'],
                    'pendientes': stats['pendientes'],
                    'inactivas': stats['inactivas'],
                    'rechazadas': stats['rechazadas']
                },
                'ultima_fecha': stats['ultima_fecha']
            },
            'actividad_reciente': list(recientes)
        })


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