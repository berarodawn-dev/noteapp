from django.db import models
from django.contrib.auth.models import AbstractUser, UserManager

class MyManager(UserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError('Please enter valid email')
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password, **extra_fields):
        extra_fields.setdefault('is_superuser' , True)
        extra_fields.setdefault('is_staff' , True)
        return self.create_user(email, password, **extra_fields)
            
    


class User(AbstractUser):
    """
    ABU aleady has these fields by default

    id
    password
    last_login
    is_superuser
    username (Special, Unique Constraint)
    first_name
    last_name
    email (Special)
    is_staff
    is_active
    date_joined
    """
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []
    objects = MyManager()
    username = None

    email = models.EmailField(max_length=250, unique=True)
    



class Note(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=100, blank=True)
    content = models.TextField(max_length=1000, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
