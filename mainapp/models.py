from django.contrib.auth.models import AbstractUser
from django.db import models #ORM подмодуль Object–Relational Mapping

class Developer(models.Model):
    name = models.CharField(max_length=50, null=False)
    surname = models.CharField(max_length=50, null=False)
    email = models.EmailField(max_length=150, null=False)
    salary = models.IntegerField(null=False)
    birth_date = models.DateField(null=True)


    def __str__(self):# как объект будет отображаться в виде строки
        return f"{self.first_name} {self.surname}"
