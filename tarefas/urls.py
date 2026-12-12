from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('editar/<int:homenagem_id>/', views.editar_homenagem, name='editar_homenagem'),
    path('destaque/<int:homenagem_id>/', views.alternar_destaque, name='alternar_destaque'),
    path('excluir/<int:homenagem_id>/', views.excluir_homenagem, name='excluir_homenagem'),
]