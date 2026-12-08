from django.urls import path, include 
from . import views
from .views import JuegoViewSet, CategoriaViewSet, PedidoViewSet
from rest_framework.routers import DefaultRouter
from django.contrib.auth import views as auth_views

router = DefaultRouter()
router.register(r'categorias', views.CategoriaViewSet, basename='categoria')
router.register(r'juegos', views.JuegoViewSet, basename='juego')
router.register(r'pedidos', views.PedidoViewSet, basename='pedido')

urlpatterns = [ 
    path('', views.inicio, name='inicio'),
    path('juego/<int:juego_id>/', views.detalle, name='detalle'),
    path('juego/<int:juego_id>/pedido/', views.pedido, name='pedido'),
    path('pedido_exitoso/<str:codigo>/', views.pedido_exitoso, name='pedido_exitoso'),
    path('api/', include(router.urls)),
    path('registro/', views.registro, name='registro'),
    path('login/', auth_views.LoginView.as_view(template_name='catalogo/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='inicio'), name='logout'),
    path('mis_pedidos/', views.mis_pedidos, name='mis_pedidos'),
]
 