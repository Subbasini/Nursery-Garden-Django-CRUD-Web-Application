from django.db import models
class Plant_Details(models.Model):
    plant_name=models.CharField(max_length=20)
    plant_type=models.CharField(max_length=20)
    plant_price=models.DecimalField(max_digits=8,decimal_places=2)
    plant_benefit=models.TextField()
    def __str__(self):
        return f"{self.plant_name}-{self.plant_price}"
# Create your models here.
