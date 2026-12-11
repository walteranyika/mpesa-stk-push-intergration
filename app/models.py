from django.db import models



# Create your models here.
class Payment(models.Model):
    mid = models.CharField(max_length = 100, unique = True)
    cid = models.CharField(max_length = 100, unique = True)
    phone = models.CharField(max_length = 20, null=True)
    status = models.BooleanField(default = False)
    amount = models.PositiveIntegerField(default = 0)
    code = models.CharField(max_length = 20, null = True, blank = True)
    created_at = models.DateTimeField(auto_now_add = True)
    updated_at = models.DateTimeField(auto_now = True)

