from django.db import models


class Profile(models.Model):
    username = models.CharField(max_length=150, unique=True)
    email = models.CharField(max_length=254, unique=True)
    password = models.CharField(max_length=128)
    profile_picture = models.ImageField(
        upload_to='profile_pictures/'
    )
    dob = models.DateField(null=True, blank=True)

    @property
    def is_authenticated(self):
        return True