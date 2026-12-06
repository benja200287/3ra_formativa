from django.urls import path
from . import views

urlpatterns = [ 
    path('', views.inicio, name='inicio'),
    path('juego/<int:juego_id>/', views.detalle, name='detalle'),
    path('juego/<int:juego_id>/pedido/', views.pedido, name='pedido'),
    path('pedido_exitoso/<str:codigo>/', views.pedido_exitoso, name='pedido_exitoso'),
]
 