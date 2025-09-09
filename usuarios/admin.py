from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User
from .models import PerfilUsuario

class PerfilUsuarioInline(admin.StackedInline):
    model = PerfilUsuario
    can_delete = False
    verbose_name_plural = 'Perfil'

class UsuarioPersonalizado(UserAdmin):
    inlines = (PerfilUsuarioInline,)

# Re-registrar UserAdmin
admin.site.unregister(User)
admin.site.register(User, UsuarioPersonalizado)

@admin.register(PerfilUsuario)
class PerfilUsuarioAdmin(admin.ModelAdmin):
    list_display = ('usuario', 'telefono', 'fecha_creacion')
    list_filter = ('fecha_creacion',)
    search_fields = ('usuario__username', 'usuario__email', 'telefono')
    ordering = ('-fecha_creacion',)