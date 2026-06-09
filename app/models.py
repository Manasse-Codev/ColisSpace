from django.db import models
from django.db.models.fields import IntegerField
from django.utils import timezone
import random

# Create your models here.
class Parcel(models.Model):
    tracking_number = models.CharField(max_length=50, unique=True)
    adress_dep = models.CharField (max_length=100)
    adress_arr = models.CharField (max_length=100)
    weight = models.IntegerField ()
    status = IntegerField(default=0)
    date = models.DateTimeField(default=timezone.now)
    def save(self, *args, **kwargs):
        if not self.tracking_number:
            self.tracking_number = 'CI' + str(random.randint(111, 999999))
        super().save(*args, **kwargs)
    def __str__(self):
        return  f"Colis N°{self.id} -{self.weight} Kg"
