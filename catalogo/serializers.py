from rest_framework import serializers
from .models import Cancion, Pedido

class CancionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cancion
        fields = '__all__'

    
    def validate_precio(self, value):
        if value <= 0:
            raise serializers.ValidationError("El precio de la canción debe ser mayor a 0.")
        return value

class PedidoSerializer(serializers.ModelSerializer):
    cancion_titulo = serializers.ReadOnlyField(source='cancion.titulo')

    class Meta:
        model = Pedido
        fields = ['id', 'cliente', 'cancion', 'cancion_titulo', 'cantidad', 'fecha']

    def validate_cantidad(self, value):
        if value < 1:
            raise serializers.ValidationError("La cantidad mínima de un pedido es 1.")
        return value