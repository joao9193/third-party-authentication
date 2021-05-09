from django.db import models


class Connection(models.Model):
    # user = Foreign Key for User model @Prathmesh
    token = models.BinaryField(max_length=512)
    domain = models.URLField()
    permission = models.JSONField() # @Prathmesh
