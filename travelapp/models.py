from django.db import models

# Create your models here.
class Travel(models.Model):
    place=models.CharField(max_length=15)
    price=models.FloatField()
    date=models.DateField()
    days=models.IntegerField()

    def __str__(self):
        return f"{self.place}"
