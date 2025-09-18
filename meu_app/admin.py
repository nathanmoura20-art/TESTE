from django.contrib import admin
from .models import Tarefa
# Register your models here.

admin.site.register(Tarefa)
class TarefaAdmin(admin.ModelAdmin):
    list_display = ('id', 'titulo', 'status', 'data_inicio', 'data_termino')
    list_filter = ('status',)
    search_fields = ('titulo', 'descricao')