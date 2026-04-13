from django.db import models

# Create your models here.
class Destination(models.Model):
    image = models.ImageField(upload_to='up_loaded/', default='3.png')
    place = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField()
    
