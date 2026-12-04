from django.db import models

# Create your models here.
class Employee(models.Model):
        name = models.CharField(max_length=50)
        age= models.PositiveIntegerField()
        email =models.EmailField()
        salary = models.FloatField()
        designation = models.CharField(max_length=100)

        def __str__(self):
                return self.name
