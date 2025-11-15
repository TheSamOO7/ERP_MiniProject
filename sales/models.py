from django.db import models

# Create your models here.
class Customer(models.Model):
    customer_code = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    city = models.CharField(max_length=50)

    def __str__(self):
        return self.name

class SalesOrder(models.Model):
    order_no = models.CharField(max_length=50, unique=True)
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    order_date = models.DateField()
    amount = models.DecimalField(decimal_places=2, max_digits=10)

    def __str__(self):
        return self.order_no