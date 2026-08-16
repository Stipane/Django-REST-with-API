from django.db import models

class Course(models.Model):
    title = models.CharField(max_length=200)
    language = models.CharField(max_length=200)
    description = models.CharField(max_length=400)
    section = models.CharField(max_length=200)
    lesson = models.CharField(max_length=200)
    progress = models.CharField(max_length=20)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.title

