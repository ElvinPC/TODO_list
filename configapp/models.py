from django.db import models
from django.contrib.auth.models import AbstractBaseUser,BaseUserManager,PermissionsMixin
class CustomUserManager(BaseUserManager):
    def create_user(self,username,password=None,**extra_fields):
        if not username:
            raise ValueError('Username kiritish shart!')
        user =self.model(username=username,**extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self,username,password,**extra_fields):
        extra_fields.setdefault('is_admin',True)
        # extra_fields.setdefault('is_staff',True)

        if extra_fields.get('is_admin')is not True:
            raise ValueError('Superuser is_admin=True bolishi kerak!')
        # if extra_fields.get('is_staff') is not True:
        #     raise ValueError('Superuser is_staff=True bolishi kerak!')
        return self.create_user(username,password,**extra_fields)

class User(AbstractBaseUser,PermissionsMixin):
    username =models.CharField(max_length=50,null=True,blank=True,unique=True)
    email =models.EmailField(unique=True,max_length=50,blank=True)
    is_admin = models.BooleanField(default=False)
    is_user =models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    object = CustomUserManager()

    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = []

    def __str__(self):
        return self.username

    @property
    def is_superuser(self):
        return self.is_admin

class ToDoList(models.Model):
    title =models.CharField(max_length=50)
    done =models.BooleanField(default=False)
    done_time =models.DateTimeField()
    user =models.ForeignKey(User,on_delete=models.CASCADE)