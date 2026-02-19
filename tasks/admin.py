from django.contrib import admin
from .models import Task


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    """
    Configuración del panel de administración para tareas
    """
    list_display = ['titulo', 'usuario', 'estado', 'fecha_creacion']
    list_filter = ['estado', 'fecha_creacion']
    search_fields = ['titulo', 'descripcion', 'usuario__username']
    list_editable = ['estado']
    readonly_fields = ['fecha_creacion']