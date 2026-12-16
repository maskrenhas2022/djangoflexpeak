from django.contrib import admin
from .models import LicaoPython, TentativaCodigo


@admin.register(LicaoPython)
class LicaoPythonAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'modulo', 'nivel', 'em_destaque', 'criada_em')
    list_filter = ('nivel', 'em_destaque', 'modulo')
    search_fields = ('titulo', 'explicacao', 'orientacao_professor')


@admin.register(TentativaCodigo)
class TentativaCodigoAdmin(admin.ModelAdmin):
    list_display = ('licao', 'aprovado', 'enviada_em')
    list_filter = ('aprovado', 'licao')