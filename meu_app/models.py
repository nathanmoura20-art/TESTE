from django.db import models

# Create your models here.
class Tarefa(models.Model):
    STATUS_TAREFA = [
        ('P', 'Pendente'),
        ('C', 'Concluída'),
        ('A', 'Em andamento'),
    ]

    titulo = models.CharField(
        max_length=100,
        null=False,
        blank=False
    )

    descricao = models.TextField(
        null=True,
        blank=True
    )

    data_inicio = models.DateField(
        null=True,
        blank=True
    )

    data_termino = models.DateField(
        null=True,
        blank=True
    )

    status = models.CharField(
        max_length=1,
        choices=STATUS_TAREFA,
        default='P'
    )

    def __str__(self):
        return self.titulo
