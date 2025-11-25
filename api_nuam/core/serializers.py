from rest_framework import serializers
from .models import (
    CalificacionesTributarias,
    CargasMasivas,
    ErroresCarga,
    InstrumentosNoInscritos,
    Usuarios
)


class CalificacionesTributariasSerializer(serializers.ModelSerializer):
    class Meta:
        model = CalificacionesTributarias
        fields = '__all__'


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
