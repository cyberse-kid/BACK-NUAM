from django.db import models


class CalificacionesTributarias(models.Model):
    id_calificacion = models.AutoField(primary_key=True)
    instrumento = models.CharField(max_length=255)
    tipo_calificacion = models.CharField(max_length=100)  # Monto / Factor
    monto_original = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    factor_calculado = models.DecimalField(max_digits=10, decimal_places=6, null=True, blank=True)
    fecha_registro = models.DateTimeField(auto_now_add=True)
    estado = models.CharField(max_length=50, default="Activa")
    usuario_responsable = models.CharField(max_length=255)
    observaciones = models.TextField(null=True, blank=True)

    def __str__(self):
        return f"{self.instrumento} - {self.tipo_calificacion}"


class CargasMasivas(models.Model):
    id_carga = models.AutoField(primary_key=True)
    nombre_archivo = models.CharField(max_length=255)
    tipo_archivo = models.CharField(max_length=100)  # DJ1948 / Factores
    cantidad_registros = models.IntegerField()
    registros_validos = models.IntegerField()
    registros_erroneos = models.IntegerField()
    fecha_carga = models.DateTimeField(auto_now_add=True)
    ruta_archivo_error = models.CharField(max_length=500, null=True, blank=True)
    usuario_responsable = models.CharField(max_length=255)

    def __str__(self):
        return self.nombre_archivo


class ErroresCarga(models.Model):
    id_error = models.AutoField(primary_key=True)
    id_carga = models.ForeignKey(CargasMasivas, on_delete=models.CASCADE, related_name="errores")
    linea_archivo = models.IntegerField()
    descripcion_error = models.TextField()
    registro_original = models.TextField()

    def __str__(self):
        return f"Error en línea {self.linea_archivo}"


class InstrumentosNoInscritos(models.Model):
    id_instrumento = models.AutoField(primary_key=True)
    nombre_instrumento = models.CharField(max_length=255)
    descripcion = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.nombre_instrumento


class Usuarios(models.Model):
    id_usuario = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=255)
    correo = models.EmailField(unique=True)
    rol = models.CharField(max_length=100)  # Admin / Usuario
    fecha_registro = models.DateTimeField(auto_now_add=True)
    ultimo_login = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return self.nombre
