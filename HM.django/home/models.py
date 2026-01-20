from django.db import models

class Home(models.Model):
    title = models.CharField(50)
    region = models.CharField(max_length=50)
    size = models.IntegerField()
    price = models.IntegerField()
    desc = models.TextField()

    def __str__(self):
        return self.title