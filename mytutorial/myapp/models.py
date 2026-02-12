from django.db import models

# Create your models here.
class Contact(models.Model):   # 👈 Capital M sahi hai
    name = models.CharField(max_length=100)
    email = models.EmailField()

    def _str_(self):
        return self.name 
        