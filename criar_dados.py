from agenda.models import AgendaItem

# Criar os itens pré-carregados
AgendaItem.objects.create(
    titulo='Academia na manhã',
    descricao='Treino de musculação das 6h às 7h',
    categoria='academia',
    status='pendente'
)

AgendaItem.objects.create(
    titulo='Horário de almoço',
    descricao='Almoço com os colegas na cafeteria',
    categoria='almoco',
    status='pendente'
)

AgendaItem.objects.create(
    titulo='Reunião',
    descricao='Reunião de planejamento do projeto',
    categoria='reuniao',
    status='pendente'
)

AgendaItem.objects.create(
    titulo='Dentista',
    descricao='Consulta com o dentista para limpeza',
    categoria='dentista',
    status='pendente'
)

AgendaItem.objects.create(
    titulo='Basquete',
    descricao='Jogo de basquete com os amigos à noite',
    categoria='basquete',
    status='concluido'
)

print("5 registros criados com sucesso!")
