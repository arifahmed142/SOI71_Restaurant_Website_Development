from django.db import models
from django.core.validators import MaxValueValidator, MinValueValidator

# Create your models here.
class reservation(models.Model):
    code = models.CharField(primary_key=True, max_length=10)
    customer = models.ForeignKey('User.Customer', on_delete=models.CASCADE, related_name='Reservation_customer')
    seat = models.IntegerField( validators=[MaxValueValidator(12), MinValueValidator(2)],null=False, blank=False)
    time = models.TimeField(blank=False, null=False)
    date = models.DateField(blank=False, null=False)
    duration = models.IntegerField( validators=[MaxValueValidator(3),MinValueValidator(1)], blank=False, null=False)
    status = models.CharField(max_length=10, default='Pending')