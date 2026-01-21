from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

class AuthUserModel(AbstractUser):
    User_type=[
        ('seeker','seeker'),
        ('recruitor','recruitor'),
    ]
    image=models.ImageField(upload_to='user/',null=True)
    user_type=models.CharField(choices=User_type,max_length=200,null=True)
    
    def __str__(self):
        return f'{self.username}--{self.user_type}'
    
class jobModel(models.Model):
    user=models.ForeignKey(AuthUserModel,on_delete=models.CASCADE,null=True)
    title=models.CharField(max_length=200)
    description=models.TextField()
    salary=models.IntegerField()
    location=models.CharField(max_length=200)
    created_at=models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.title
    