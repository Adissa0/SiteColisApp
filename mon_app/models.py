
from django.utils import timezone
import random

from django.db import models

"""
     Status: 
     0 : enregistrer
     1: envoyer
     2: livrer
"""
# Create your models here.
class Parcels(models.Model):
     tracking = models.CharField(max_length=10, unique=True) # Pour l'id BEN229-pk
     adress_dep = models.CharField(max_length=15)
     adress_arr = models.CharField(max_length=15)
     weight = models.IntegerField()
     status = models.IntegerField(default=0)
     date = models.DateTimeField(default=timezone.now)

     
     def save(self, *args, **kwargs):
          if not self.tracking:
               self.tracking = 'BEN229-' + str(random.choice(range(100))) # A ne pas ignoré --> default set
          super().save(*args, **kwargs)
     
     def __str__(self) -> str:
          return f"Colis N°{self.pk} - {self.adress_dep} "