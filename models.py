from django.db import models

class Patient(models.Model):
    age = models.IntegerField()
    sex = models.IntegerField()
    cp = models.IntegerField()
    trestbps = models.IntegerField()
    chol = models.IntegerField()
    thalach = models.IntegerField()
    oldpeak = models.FloatField()
    result = models.CharField(max_length=50)

    def __str__(self):
        return f"Patient {self.age} - {self.result}"