from django.db import models
from user_auth.models import User

class Connection(models.Model):
    # user = models.ForeignKey(User, )
    token = models.TextField(max_length=512)
    domain = models.URLField()
    permission = models.JSONField() # Check @Prathamesh
