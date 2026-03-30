from django.db import models

class AgendaItem(models.Model):
    CATEGORIA_CHOICES = [
        ('academia', 'Academia'),
        ('almoco', 'Almoço'),
        ('reuniao', 'Reunião'),
        ('dentista', 'Dentista'),
        ('basquete', 'Basquete'),
    ]
    
    STATUS_CHOICES = [
        ('pendente', 'Pendente'),
        ('concluido', 'Concluído'),
    ]
    
    titulo = models.CharField(max_length=200)
    descricao = models.TextField(blank=True, null=True)
    categoria = models.CharField(max_length=20, choices=CATEGORIA_CHOICES)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pendente')
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.titulo
    
    class Meta:
        ordering = ['-criado_em']
        verbose_name = 'Item da Agenda'
        verbose_name_plural = 'Itens da Agenda'
