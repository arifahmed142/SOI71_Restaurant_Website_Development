from django.db import models

# Create your models here.
class Order(models.Model):
    code = models.CharField(primary_key=True, max_length=10)
    customer = models.ForeignKey('User.Customer', on_delete=models.CASCADE, related_name='Cart_customer')
    

class MyCart(models.Model):
    customer = models.ForeignKey('User.Customer', on_delete=models.CASCADE, related_name='Cart_customer')

class Cart(models.Model):
    food = models.ForeignKey('Menu.Food', on_delete=models.CASCADE, related_name='Cart_Food')
    mycart = models.ForeignKey('Order.MyCart', on_delete=models.CASCADE, related_name='Cart_indentity')
    quantity = models.PositiveIntegerField(default=1)
    order = models.ForeignKey('Order.MyCart', on_delete=models.CASCADE, related_name='Cart_Order')