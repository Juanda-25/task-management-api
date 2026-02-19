from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Task
from .serializers import TaskSerializer, TaskCreateSerializer, TaskUpdateSerializer


class TaskListCreateView(generics.ListCreateAPIView):
    """
    Vista para listar y crear tareas
    GET /api/tasks - Listar todas las tareas del usuario autenticado
    POST /api/tasks - Crear una nueva tarea
    """
    permission_classes = [IsAuthenticated]
    serializer_class = TaskSerializer

    def get_queryset(self):
        """
        Retornar solo las tareas del usuario autenticado
        Filtrar por estado si se proporciona el parámetro 'estado'
        """
        queryset = Task.objects.filter(usuario=self.request.user)
        
        # Filtro opcional por estado
        estado = self.request.query_params.get('estado', None)
        if estado is not None:
            if estado.lower() == 'true' or estado == '1':
                queryset = queryset.filter(estado=True)
            elif estado.lower() == 'false' or estado == '0':
                queryset = queryset.filter(estado=False)
        
        return queryset

    def get_serializer_class(self):
        """
        Usar TaskCreateSerializer para POST, TaskSerializer para GET
        """
        if self.request.method == 'POST':
            return TaskCreateSerializer
        return TaskSerializer

    def perform_create(self, serializer):
        """
        Guardar la tarea con el usuario autenticado
        """
        serializer.save(usuario=self.request.user)

    def create(self, request, *args, **kwargs):
        """
        Crear una nueva tarea
        """
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        
        # Usar TaskSerializer para la respuesta
        response_serializer = TaskSerializer(
            serializer.instance,
            context={'request': request}
        )
        
        return Response({
            'message': 'Tarea creada exitosamente',
            'task': response_serializer.data
        }, status=status.HTTP_201_CREATED)


class TaskDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    Vista para obtener, actualizar y eliminar una tarea específica
    GET /api/tasks/{id} - Obtener tarea
    PUT /api/tasks/{id} - Actualizar tarea
    PATCH /api/tasks/{id} - Actualizar parcialmente tarea
    DELETE /api/tasks/{id} - Eliminar tarea
    """
    permission_classes = [IsAuthenticated]
    serializer_class = TaskSerializer

    def get_queryset(self):
        """
        Retornar solo las tareas del usuario autenticado
        """
        return Task.objects.filter(usuario=self.request.user)

    def get_serializer_class(self):
        """
        Usar TaskUpdateSerializer para PUT/PATCH, TaskSerializer para GET
        """
        if self.request.method in ['PUT', 'PATCH']:
            return TaskUpdateSerializer
        return TaskSerializer

    def update(self, request, *args, **kwargs):
        """
        Actualizar una tarea
        """
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)

        # Usar TaskSerializer para la respuesta
        response_serializer = TaskSerializer(
            serializer.instance,
            context={'request': request}
        )

        return Response({
            'message': 'Tarea actualizada exitosamente',
            'task': response_serializer.data
        })

    def destroy(self, request, *args, **kwargs):
        """
        Eliminar una tarea
        """
        instance = self.get_object()
        task_title = instance.titulo
        self.perform_destroy(instance)
        
        return Response({
            'message': f'Tarea "{task_title}" eliminada exitosamente'
        }, status=status.HTTP_200_OK)