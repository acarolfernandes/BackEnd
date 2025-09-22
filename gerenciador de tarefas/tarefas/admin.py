from django.contrib import admin
from .models import Tarefa

@admin.register(Tarefa)
class TarefaAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'prazo', 'concluida', 'criado_em')
    list_filter = ('concluida', 'prazo')
    search_fields = ('titulo',)
