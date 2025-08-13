from django.db import models

# Create your models here.

class Division(models.Model):
    title = models.CharField(max_length=150)
    uid = models.IntegerField(unique=False, default=1)

    def __str__(self):
        return self.title 
    

class District(models.Model):
    title = models.CharField(max_length=150)
    division = models.ForeignKey(Division, on_delete=models.CASCADE, blank=True, null=True)
    uid = models.IntegerField(unique=False, default=1)

    def __str__(self):
        return self.title 

class Upazilla(models.Model):
    uid = models.IntegerField(unique=False, default=1)
    title = models.CharField(max_length=150)
    division = models.ForeignKey(Division, on_delete=models.CASCADE, blank=True, null=True)
    district = models.ForeignKey(District, on_delete=models.CASCADE, blank=True, null=True)

    def __str__(self):
        return self.title 
