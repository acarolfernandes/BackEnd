from django.urls import path
from . import views

urlpatterns = [
    path("", views.tarefa_list, name="tarefa_list"),
    path("<int:pk>/", views.tarefa_detail, name="tarefa_detail"),
    path("nova/", views.tarefa_create, name="tarefa_create"),
    path("<int:pk>/editar/", views.tarefa_edit, name="tarefa_edit"),
    path("<int:pk>/excluir/", views.tarefa_delete, name="tarefa_delete"),
]
