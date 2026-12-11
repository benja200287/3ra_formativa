from django.contrib import admin
from .models import Categoria, Juego, Pedido

def formato_clp(valor):
    if valor is None:
        return "-"
    monto = int(round(float(valor)))
    return f"${monto:,}".replace(",", ".")

# Register your models here.
@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'descripcion')
    search_fields = ('nombre',)

@admin.register(Juego)
class JuegoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'categoria', 'cantidad_jugadores', 'edad_minima', 'disponible', 'stock', 'precio_clp', 'imagen')
    list_filter = ('categoria', 'disponible')
    search_fields = ('nombre',)

    @admin.display(description='Precio', ordering='precio')
    def precio_clp(self, obj):
        return formato_clp(obj.precio)

@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = (
        'codigo',
        'usuario',
        'juego',
        'nombre_cliente',
        'email_cliente',
        'telefono_cliente',
        'cantidad',
        'fecha_pedido',
        'precio_unitario_clp',
        'precio_total_clp',
    )
    list_filter = ('usuario', 'juego')
    search_fields = (
        'codigo',
        'usuario__username',
        'nombre_cliente',
        'email_cliente',
    )
    list_select_related = ('usuario', 'juego')

    @admin.display(description='Precio Unitario')
    def precio_unitario_clp(self, obj):
        base = obj.precio_unitario if obj.precio_unitario is not None else getattr(obj.juego, 'precio', None)
        return formato_clp(base)

    @admin.display(description='Precio Total')
    def precio_total_clp(self, obj):
        return formato_clp(obj.total())



