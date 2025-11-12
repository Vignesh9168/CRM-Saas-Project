from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils.text import slugify


class User(AbstractUser):
    #Saas owner admin, removing django default admin
    is_platform_admin = models.BooleanField(default=False)
    #which company currently the user in 
    active_company = models.ForeignKey(
        "company",null =True, blank= True , on_delete=models.SET_NULL,
        related_name="active_users"      )                             #reverse lookup
                                            




class Company(models.Model):
    name = models.CharField(max_length=150)
    slug = models.SlugField(unique=True, max_length=160)
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name="owned_companies"
                              )
    created_at = models.DateTimeField(auto_now_add=True)


    def save(self,*args,**kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
            return super().save(*args,**kwargs)
        
    def __str__(self):
        return f"{self.name} - {self.owner}"



class Role(models.Model):
    company = models.ForeignKey("company", on_delete=models.CASCADE, related_name= "roles")
    name = models.CharField(max_length=80)
    # Store a list of permission codes like ["EMPLOYEE_VIEW", "EMPLOYEE_CREATE"]
    permissions = models.JSONField(default=list)
    
    #A single company cannot have two roles with the same name.
    class Meta:
        unique_together = ("company","name")
        
    def __str__(self):
        return f"{self.company.name} - {self.name}"


class Membership(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE,
                            related_name="memberships")
    company = models.ForeignKey(Company, on_delete=models.CASCADE,
                            related_name="memberships")
    role = models.ForeignKey(Role, on_delete=models.PROTECT,
                            related_name="memberships")
    is_active = models.BooleanField(default=True)
    invited_email = models.EmailField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ("user", "company")
    def __str__(self):
        return f"{self.user.username} @ {self.company.name} ({self.role.name})"
    
    











