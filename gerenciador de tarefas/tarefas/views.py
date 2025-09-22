from django.shortcuts import render, get_object_or_404, redirect
from .models import Tarefa
from django import forms

# Formulário
class TarefaForm(forms.ModelForm):
    class Meta:
        model = Tarefa
        fields = ["titulo", "descricao", "concluida", "prazo"]

# Listagem
def tarefa_list(request):
    tarefas = Tarefa.objects.all().order_by("prazo")
    return render(request, "tarefas/tarefa_list.html", {"tarefas": tarefas})

# Detalhe
def tarefa_detail(request, pk):
    tarefa = get_object_or_404(Tarefa, pk=pk)
    return render(request, "tarefas/tarefa_detail.html", {"tarefa": tarefa})

# Criar
def tarefa_create(request):
    if request.method == "POST":
        form = TarefaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("tarefa_list")
    else:
        form = TarefaForm()
    return render(request, "tarefas/tarefa_form.html", {"form": form})

# Editar
def tarefa_edit(request, pk):
    tarefa = get_object_or_404(Tarefa, pk=pk)
    if request.method == "POST":
        form = TarefaForm(request.POST, instance=tarefa)
        if form.is_valid():
            form.save()
            return redirect("tarefa_list")
    else:
        form = TarefaForm(instance=tarefa)
    return render(request, "tarefas/tarefa_form.html", {"form": form})

# Excluir
def tarefa_delete(request, pk):
    tarefa = get_object_or_404(Tarefa, pk=pk)
    if request.method == "POST":
        tarefa.delete()
        return redirect("tarefa_list")
    return render(request, "tarefas/tarefa_confirm_delete.html", {"tarefa": tarefa})
