from django.contrib import admin
from .models import AgendaItem

@admin.register(AgendaItem)
class AgendaItemAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'categoria', 'status', 'criado_em')
    list_filter = ('categoria', 'status')
    search_fields = ('titulo', 'descricao')
    fieldsets = (
        ('Informações Básicas', {
            'fields': ('titulo', 'descricao')
        }),
        ('Categoria e Status', {
            'fields': ('categoria', 'status')
        }),
    )
