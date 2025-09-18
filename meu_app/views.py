from rest_framework import viewsets
from .models import Tarefa
from .serializers import TarefaSerializer

# Create your views here.

class TarefaViewSet(viewsets.ModelViewSet):
    queryset = Tarefa.objects.all().order_by('-id')
    serializer_class = TarefaSerializer