from rest_framework import serializers
from .models import (
    CalificacionesTributarias,
    CargasMasivas,
    ErroresCarga,
    InstrumentosNoInscritos,
    Usuarios
)


class CalificacionesTributariasSerializer(serializers.ModelSerializer):
    id = serializers.IntegerField(source='id_calificacion', read_only=True)

    class Meta:
        model = CalificacionesTributarias
        fields = [
            'id',
            'id_calificacion',
            'instrumento',
            'tipo_calificacion',
            'monto_original',
            'factor_calculado',
            'fecha_registro',
            'estado',
            'usuario_responsable',
            'observaciones'
        ]



class CargasMasivasSerializer(serializers.ModelSerializer):
    class Meta:
        model = CargasMasivas
        fields = '__all__'


class ErroresCargaSerializer(serializers.ModelSerializer):
    class Meta:
        model = ErroresCarga
        fields = '__all__'


class InstrumentosNoInscritosSerializer(serializers.ModelSerializer):
    class Meta:
        model = InstrumentosNoInscritos
        fields = '__all__'


class UsuariosSerializer(serializers.ModelSerializer):
    class Meta:
        model = Usuarios
        fields = '__all__'
