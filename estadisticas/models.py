from django.db import models

class Registro(models.Model):
    categoria = models.CharField(max_length=100)
    cantidad = models.IntegerField()

    class Meta:
        db_table = "registros"

    def __str__(self):
        return self.categoria