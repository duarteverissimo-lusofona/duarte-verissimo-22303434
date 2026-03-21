from django.db import models

class Festival(models.Model):
    nome = models.CharField(max_length=100)
    data_inicio = models.DateField()
    data_fim = models.DateField()
    local = models.CharField(max_length=200)

    def __str__(self):
        return self.nome

