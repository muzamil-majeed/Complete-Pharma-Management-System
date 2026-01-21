from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone

# Create your models here.

class User(AbstractUser):
    ROLE_CHOICES = (
        ("admin","Admin"),
        ("staff","Staff"),
        ("pharmacist","Pharmacist")
    )
    role = models.CharField(max_length=50,choices=ROLE_CHOICES,default="admin")

    REQUIRED_FIELDS = ["email", "role"]


    def save(self,*args,**kwargs):
        if self.role == "admin":
            self.is_staff = True
            self.is_superuser = True
        elif self.role == "staff":
            self.is_staff = True
            self.is_superuser = False
        super().save(*args,**kwargs)

    def __str__(self):
        return f"{self.username} {self.role}"
    


class MedicineModel(models.Model):
    name = models.CharField(max_length=200)
    company = models.CharField(max_length= 200,null=True,blank=True)
    price = models.DecimalField(max_digits=10,decimal_places=2)
    quantity  = models.PositiveIntegerField(default=0)
    expiry_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def is_expired(self):
        return self.expiry_date < timezone.now().date()
    

    def __str__(self):
        return f"{self.name}  {self.quantity}"