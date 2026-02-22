from django.urls import path
from . import views

urlpatterns=[
	path('inserir', views.inserir, name='inserir'),
	path('camiseta', views.camiseta, name='camiseta'),
	path('fase_1', views.fase_1, name='fase_1'),
	path('relatorio', views.relatorio, name='relatorio'),
	path('placar', views.placar, name='placar'),
]
