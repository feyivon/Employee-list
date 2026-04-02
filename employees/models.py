from django.db import models

# Create your models here.
class Employees(models.Model):
    firstname = models.CharField(max_length=100)
    lastname = models.CharField(max_length= 100)
    email = models.EmailField(max_length=100, unique= True)
    photo = models.ImageField(upload_to="images")
    designation = models.CharField(max_length= 100)
    phone_number = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.firstname