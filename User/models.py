from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin

# Create your models here.
class manager(BaseUserManager):
    def create_user(self,email,password=None, **extra_fields):
        if email:
            email = self.normalize_email(email)
            user = self.model(
                email = email,
                **extra_fields
            )
            user.set_password(password)
            user.save(using=self._db)
            return user
        else:
            raise ValueError('Email Not Found!')

    def create_superuser(self,email,password=None,**extra_fields):
        extra_fields.setdefault('is_staff',True)
        extra_fields.setdefault('is_active',True)
        extra_fields.setdefault('is_superuser',True)
        return self.create_user(email,password,**extra_fields)

class Profile(AbstractBaseUser,PermissionsMixin):
    name = models.CharField(max_length=50, blank=False, null=False)
    email = models.EmailField(max_length=50, blank=False, null=False, primary_key=True)
    phone = models.CharField(max_length=14, blank=False, null=False, unique=True)
    objects = manager()

    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['phone']


class Customer(Profile):
    district = models.CharField(max_length=20,blank=True, null=True)
    area = models.CharField(max_length=20, blank=True, null=True)
    address = models.TextField(max_length=200, blank=True, null=True)
    photo = models.ImageField(upload_to='Profile/Customer', blank=True, null=True)
    is_staff = False

class Rider(Profile):
    address = models.TextField(max_length=200, blank=True, null=True)
    photo = models.ImageField(upload_to='Profile/Rider', blank=True, null=True)
    working_area = models.CharField(max_length=15, blank=True, null=True)
    is_staff = True

class Manager(Profile):
    pass