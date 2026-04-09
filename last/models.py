from django.db import models
from django.utils import timezone

class Qazetci(models.Model):
    firstname = models.CharField(max_length=100)
    lastname = models.CharField(max_length=100)
    biografi = models.TextField(blank=True, null=True)
    
    def __str__(self):
        return f'{self.firstname} ______ {self.lastname}'


class Text(models.Model):
    yazici = models.ForeignKey(Qazetci, on_delete=models.CASCADE, related_name='texts')
    basliq = models.CharField(max_length=50)
    aciqlama = models.CharField(max_length=80)
    metn = models.TextField()
    seher = models.CharField(max_length=30)
    aktiv = models.BooleanField(default=True)
    guncel_tarix = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.basliq