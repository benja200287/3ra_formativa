from django.db import transaction
from rest_framework import serializers

from .models import Categoria, Juego, Pedido


class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = ['id', 'nombre', 'descripcion']


class JuegoSerializer(serializers.ModelSerializer):
    categoria = serializers.CharField(
        source='categoria.nombre',
        read_only=True,
    )
    agotado = serializers.SerializerMethodField()
    imagen = serializers.ImageField(use_url=True)

    class Meta:
        model = Juego
        fields = [
            'id',
            'nombre',
            'descripcion',
            'categoria',
            'cantidad_jugadores',
            'edad_minima',
            'disponible',
            'stock',
            'precio',
            'imagen',
            'agotado',
        ]

    def get_agotado(self, obj):
        return obj.stock == 0 or not obj.disponible


class PedidoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pedido
        fields = [
            'id',
            'juego',
            'telefono_cliente',
            'cantidad',
            'usuario',
            'codigo',
            'nombre_cliente',
            'email_cliente',
            'precio_unitario',
            'fecha_pedido',
        ]
        read_only_fields = [
            'usuario',
            'codigo',
            'nombre_cliente',
            'email_cliente',
            'precio_unitario',
            'fecha_pedido',
        ]

    def validate_cantidad(self, value):
        if value < 1 or value > 5:
            raise serializers.ValidationError(
                'La cantidad debe estar entre 1 y 5.'
            )
        return value

    def validate(self, attrs):
        juego = attrs.get('juego')
        cantidad = attrs.get('cantidad')

        if juego is None:
            raise serializers.ValidationError({
                'juego': 'El juego es obligatorio.'
            })

        if not juego.disponible:
            raise serializers.ValidationError({
                'juego': 'Este juego no está disponible.'
            })

        if cantidad > juego.stock:
            raise serializers.ValidationError({
                'cantidad': (
                    f'Solo quedan {juego.stock} unidades disponibles.'
                )
            })

        return attrs

    def create(self, validated_data):
        request = self.context['request']
        usuario = request.user
        juego_id = validated_data['juego'].id
        cantidad = validated_data['cantidad']

        with transaction.atomic():
            juego = Juego.objects.select_for_update().get(id=juego_id)

            if not juego.disponible:
                raise serializers.ValidationError({
                    'juego': 'Este juego no está disponible.'
                })

            if cantidad > juego.stock:
                raise serializers.ValidationError({
                    'cantidad': (
                        f'Solo quedan {juego.stock} unidades disponibles.'
                    )
                })

            juego.stock -= cantidad
            if juego.stock == 0:
                juego.disponible = False
            juego.save(update_fields=['stock', 'disponible'])

            return Pedido.objects.create(
                usuario=usuario,
                juego=juego,
                nombre_cliente=usuario.first_name,
                email_cliente=usuario.email,
                telefono_cliente=validated_data['telefono_cliente'],
                cantidad=cantidad,
                precio_unitario=juego.precio,
            )