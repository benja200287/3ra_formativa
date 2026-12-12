from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.auth.models import User
from django.contrib.auth import login
from .forms import RegistroForm
from .forms import PedidoForm
from .models import Juego, Categoria, Pedido
from rest_framework import mixins, viewsets
from .serializers import JuegoSerializer, CategoriaSerializer, PedidoSerializer
from django.contrib.auth.decorators import login_required
from rest_framework.permissions import (
    AllowAny,
    BasePermission,
    IsAuthenticated,
    SAFE_METHODS,
)


class IsStaffOrReadOnly(BasePermission):
    def has_permission(self, request, view):
        return (
            request.method in SAFE_METHODS
            or (
                request.user.is_authenticated
                and request.user.is_staff
            )
        )


class JuegoViewSet(
    mixins.ListModelMixin,
    mixins.RetrieveModelMixin,
    mixins.UpdateModelMixin,
    viewsets.GenericViewSet,
):
    serializer_class = JuegoSerializer
    permission_classes = [IsStaffOrReadOnly]
    http_method_names = ['get', 'patch', 'head', 'options']

    def get_queryset(self):
        queryset = Juego.objects.all()
        if not self.request.user.is_staff:
            queryset = queryset.filter(disponible=True)

        categorias = self.request.GET.get('categoria')
        if categorias:
            queryset = queryset.filter(categoria_id=categorias)

        buscar = self.request.GET.get('buscar')
        if buscar:
            queryset = queryset.filter(nombre__icontains=buscar)
        return queryset


class CategoriaViewSet(
    mixins.ListModelMixin,
    mixins.RetrieveModelMixin,
    viewsets.GenericViewSet,
):
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer
    permission_classes = [AllowAny]


class PedidoViewSet(
    mixins.ListModelMixin,
    mixins.RetrieveModelMixin,
    mixins.CreateModelMixin,
    viewsets.GenericViewSet,
):
    serializer_class = PedidoSerializer
    permission_classes = [IsAuthenticated]
    http_method_names = ['get', 'post', 'head', 'options']

    def get_queryset(self):
        return Pedido.objects.filter(usuario=self.request.user)

    def perform_create(self, serializer):
        serializer.save(usuario=self.request.user)

# Create your views here.
def inicio(request):
    nombre = request.GET.get('nombre', '').strip()
    juegos = Juego.objects.filter(disponible=True)
    categorias = request.GET.get('categoria')
    if categorias:
        juegos = juegos.filter(categoria_id=categorias)

    if nombre:
        juegos = juegos.filter(nombre__icontains=nombre)
    return render(request, 'catalogo/inicio.html', {
        'juegos': juegos,
        'nombre': nombre,
        'categorias': Categoria.objects.all(),
        'categoria_seleccionada': categorias or '',
    })

def detalle(request, juego_id):
    juego = get_object_or_404(Juego, id=juego_id)
    return render(request, 'catalogo/detalle.html', {'juego': juego})

@login_required
def pedido(request, juego_id):
    juego = get_object_or_404(Juego, id=juego_id)
    if request.method == 'POST':
        form = PedidoForm(request.POST)
        if form.is_valid():
            cantidad = form.cleaned_data['cantidad']
            with transaction.atomic():
                juego = get_object_or_404(
                    Juego.objects.select_for_update(),
                    id=juego_id,
                )
                if not juego.disponible or cantidad > juego.stock:
                    if not juego.disponible:
                        form.add_error(None, 'Este juego no está disponible para pedidos.')
                    else:
                        form.add_error(
                            'cantidad',
                            f'Solo quedan {juego.stock} unidades disponibles.',
                        )
                else:
                    pedido = Pedido.objects.create(
                        usuario=request.user,
                        juego=juego,
                        nombre_cliente=request.user.first_name,
                        email_cliente=request.user.email,
                        telefono_cliente=form.cleaned_data['telefono_cliente'],
                        cantidad=cantidad,
                    )
                    juego.stock -= cantidad
                    if juego.stock == 0:
                        juego.disponible = False
                    juego.save(update_fields=['stock', 'disponible'])
                    return redirect('pedido_exitoso', codigo=pedido.codigo)                
                  
    else:
        form = PedidoForm()
    return render(request, 'catalogo/pedido.html', {'form': form, 'juego': juego})

@login_required
def pedido_exitoso(request, codigo):
    pedido = get_object_or_404(Pedido, codigo=codigo, usuario=request.user)
    return render(request, 'catalogo/pedido_exitoso.html', {'pedido': pedido, 'total_precio': pedido.total()})

@login_required
def mis_pedidos(request):
    pedidos = Pedido.objects.filter(
        usuario=request.user
    ).order_by('-fecha_pedido')

    for pedido in pedidos:
        pedido.total_formateado = format(
            int(pedido.total()),
            ","
        ).replace(",", ".")

    return render(
        request,
        'catalogo/mis_pedidos.html',
        {'pedidos': pedidos}
    )

def registro(request):
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            login(request, user)
            return redirect('inicio')
    else:
        form = RegistroForm()
    return render(request, 'catalogo/registro.html', {'form': form})

