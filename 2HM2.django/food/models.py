from django.db import models

class Food(models.Model):
    food_name = models.CharField(50)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    desc = models.TextField()

    def __str__(self):
        return self.food_name