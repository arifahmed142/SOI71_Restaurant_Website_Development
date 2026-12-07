from django.db import models

# Create your models here.
class Order(models.Model):
    code = models.CharField(primary_key=True, max_length=10)
    cart = models.ForeignKey('Order.Cart', on_delete=models.CASCADE, related_name='Order_Cart')

class Cart(models.Model):
    code = models.CharField(primary_key=True, max_length=10)
    food = models.ForeignKey('Menu.Food', on_delete=models.CASCADE, related_name='Cart_Food')
    customer = models.ForeignKey('User.Customer', on_delete=models.CASCADE, related_name='Cart_customer')