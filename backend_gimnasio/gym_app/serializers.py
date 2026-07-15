from rest_framework import serializers
from .models import Membresia, Entrenador, Socio, Area, Maquina

class MembresiaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Membresia
        fields = '__all__'

class EntrenadorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Entrenador
        fields = '__all__'

class SocioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Socio
        fields = ['id', 'username', 'first_name', 'last_name', 'email', 'telefono', 'fecha_nacimiento', 'membresia', 'entrenador']
        extra_kwargs = {'password': {'write_only': True}} # Por seguridad, la contraseña no se envía en los GET

    def create(self, validated_data):
        # Este método asegura que la contraseña se encripte correctamente al registrar un socio
        password = validated_data.pop('password', None)
        instance = self.Meta.model(**validated_data)
        if password is not None:
            instance.set_password(password)
        instance.save()
        return instance

class AreaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Area
        fields = '__all__'

class MaquinaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Maquina
        fields = '__all__'