from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from .models import AgendaItem
import json

@require_http_methods(["GET"])
def agenda_list(request):
    """
    View que retorna todos os itens da agenda usando ORM e JsonResponse.
    Endpoint: /api/agenda/
    """
    items = AgendaItem.objects.all().values('id', 'titulo', 'descricao', 'categoria', 'status', 'criado_em', 'atualizado_em')
    return JsonResponse(list(items), safe=False)

@require_http_methods(["GET"])
def agenda_filtrada(request):
    """
    View que filtra itens da agenda por status.
    Pode ser acessada com: /api/agenda/filtrada/?status=pendente ou /api/agenda/filtrada/?status=concluido
    Endpoint: /api/agenda/filtrada/
    """
    status = request.GET.get('status', None)
    
    if status:
        items = AgendaItem.objects.filter(status=status).values('id', 'titulo', 'descricao', 'categoria', 'status', 'criado_em', 'atualizado_em')
    else:
        items = AgendaItem.objects.all().values('id', 'titulo', 'descricao', 'categoria', 'status', 'criado_em', 'atualizado_em')
    
    return JsonResponse(list(items), safe=False)

# Create your views here.
