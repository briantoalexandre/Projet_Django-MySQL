from django.db import models

# Create your models here.

class Salarie(models.Model):
    nom = models.CharField(null=False,max_length=100, default="")
    prenom = models.CharField(null=False,max_length=100, default="")
    data_naissance = models.DateField(null=False, default="0001-01-01")
    date_embauche = models.DateField(null=False, default="0001-01-01")
    salaire = models.IntegerField(null=False, default=0)
    service = models.CharField(null=False, max_length=50, default="")

# py manage.py shell
#
# from myapp.models import Salarie
# Salarie.objects.create(nom="alex")
# print(Salarie.objects.all())