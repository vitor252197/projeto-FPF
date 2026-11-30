from django.contrib import admin
from .models import ApontamentoParada, Maquina, MotivoParada, ParadaAtipica, Turno

@admin.register(Turno)
class TurnoAdmin(admin.ModelAdmin):
    list_display = ("nome", "inicio", "fim", "ativo")
    list_filter = ("ativo",)

@admin.register(Maquina)
class MaquinaAdmin(admin.ModelAdmin):
    list_display = ("nome", "codigo", "setor", "turno", "ativo")
    list_filter = ("setor", "turno", "ativo")
    search_fields = ("nome", "codigo")

@admin.register(MotivoParada)
class MotivoAdmin(admin.ModelAdmin):
    list_display = ("descricao", "categoria", "ativo")
    list_filter = ("categoria", "ativo")

@admin.register(ApontamentoParada)
class ApontamentoAdmin(admin.ModelAdmin):
    list_display = ("maquina", "turno", "motivo", "inicio", "duracao_minutos", "status")
    list_filter = ("turno", "status", "motivo")
    date_hierarchy = "inicio"

@admin.register(ParadaAtipica)
class ParadaAtipicaAdmin(admin.ModelAdmin):
    list_display = ("maquina", "turno", "descricao", "inicio", "duracao_minutos")
    list_filter = ("turno", "maquina")
