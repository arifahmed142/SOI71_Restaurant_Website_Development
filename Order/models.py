from django.db import models

# Create your models here.
class Order(models.Model):
    id = models.AutoField(primary_key=True)
    code = f"ORD{id:04d}"
    status = models.CharField(max_length=10,default='Pending')
    delivery = models.CharField(max_length=10, default='Pending')
    customer = models.ForeignKey('User.Customer', on_delete=models.CASCADE, related_name='Order_customer')
    @property
    def code(self):
        return f"ORD{self.id:04d}"

class MyCart(models.Model):
    customer = models.ForeignKey('User.Customer', on_delete=models.CASCADE, related_name='MyCart_customer')

class Cart(models.Model):
    food = models.ForeignKey('Menu.Food', on_delete=models.CASCADE, related_name='Cart_Food')
    mycart = models.ForeignKey('Order.MyCart', on_delete=models.CASCADE, related_name='Cart_MyCart', null=True, blank=True)
    quantity = models.PositiveIntegerField(default=1)
    order = models.ForeignKey('Order.Order', on_delete=models.CASCADE, related_name='Cart_Order', blank=True, null=True)