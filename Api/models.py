from django.db import models

class Students(models.Model):
    year = models.CharField(null=True)
    name = models.CharField(max_length=100)
    department = models.CharField(max_length=100)
    email = models.EmailField(default=True)

    def __str__(self):
        return self.name
        

class Staff(models.Model):
    name = models.CharField(max_length=100)
    subject = models.CharField(max_length=100 , default=True)
    age = models.IntegerField()
    
    def __str__(self):
        return self.name



