from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('praticar/<int:licao_id>/', views.praticar_licao, name='praticar_licao'),
    path('editar/<int:licao_id>/', views.editar_licao, name='editar_licao'),
    path('destaque/<int:licao_id>/', views.alternar_destaque, name='alternar_destaque'),
    path('excluir/<int:licao_id>/', views.excluir_licao, name='excluir_licao'),
]