from rest_framework import serializers
from .models import Task


class TaskSerializer(serializers.ModelSerializer):
    """
    Serializer para el modelo Task
    """
    usuario = serializers.ReadOnlyField(source='usuario.username')
    fecha_creacion = serializers.ReadOnlyField()

    class Meta:
        model = Task
        fields = ['id', 'titulo', 'descripcion', 'estado', 'fecha_creacion', 'usuario']
        read_only_fields = ['id', 'fecha_creacion', 'usuario']

    def validate_titulo(self, value):
        """
        Validar que el título no esté vacío
        """
        if not value or value.strip() == '':
            raise serializers.ValidationError("El título no puede estar vacío")
        return value


class TaskCreateSerializer(serializers.ModelSerializer):
    """
    Serializer para crear tareas
    """
    class Meta:
        model = Task
        fields = ['titulo', 'descripcion', 'estado']

    def validate_titulo(self, value):
        if not value or value.strip() == '':
            raise serializers.ValidationError("El título no puede estar vacío")
        return value


class TaskUpdateSerializer(serializers.ModelSerializer):
    """
    Serializer para actualizar tareas
    """
    class Meta:
        model = Task
        fields = ['titulo', 'descripcion', 'estado']
        
    def validate_titulo(self, value):
        if value is not None and value.strip() == '':
            raise serializers.ValidationError("El título no puede estar vacío")
        return value