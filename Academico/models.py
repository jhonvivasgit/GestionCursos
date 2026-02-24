from django.db import models

class Curso(models.Model):
    codigo=models.CharField(max_length=6)
    nombre=models.CharField(max_length=30)
    creditos=models.PositiveIntegerField()


