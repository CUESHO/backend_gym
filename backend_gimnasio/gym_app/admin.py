from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Membresia, Entrenador, Socio, Area, Maquina

@admin.register(Membresia)
class MembresiaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'precio', 'duracion_dias')
    search_fields = ('nombre',)
    ordering = ('precio',)

@admin.register(Entrenador)
class EntrenadorAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'especialidad', 'turno')
    list_filter = ('turno', 'especialidad')
    search_fields = ('nombre',)

@admin.register(Socio)
class SocioAdmin(UserAdmin):
    list_display = ('username', 'first_name', 'last_name', 'membresia', 'entrenador')
    list_filter = ('membresia', 'entrenador')
    search_fields = ('username', 'first_name', 'last_name')
    # Añadimos los campos extra al panel nativo de Django
    fieldsets = UserAdmin.fieldsets + (
        ('Datos del Gimnasio', {'fields': ('telefono', 'fecha_nacimiento', 'membresia', 'entrenador')}),
    )

@admin.register(Area)
class AreaAdmin(admin.ModelAdmin):
    list_display = ('nombre',)
    search_fields = ('nombre',)

@admin.register(Maquina)
class MaquinaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'estado', 'area')
    list_filter = ('estado', 'area')
    search_fields = ('nombre',)