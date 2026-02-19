from django.db import models
from django.contrib.auth.models import User


class Task(models.Model):
    """
    Modelo para representar una tarea
    """
    titulo = models.CharField(max_length=200, verbose_name='Título')
    descripcion = models.TextField(blank=True, verbose_name='Descripción')
    estado = models.BooleanField(default=False, verbose_name='Completada')
    fecha_creacion = models.DateTimeField(auto_now_add=True, verbose_name='Fecha de Creación')
    usuario = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='tasks',
        verbose_name='Usuario'
    )

    class Meta:
        verbose_name = 'Tarea'
        verbose_name_plural = 'Tareas'
        ordering = ['-fecha_creacion']

    def __str__(self):
        return f"{self.titulo} - {'Completada' if self.estado else 'Pendiente'}"