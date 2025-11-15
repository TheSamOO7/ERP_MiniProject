import csv
from .models import Customer, SalesOrder
from django.utils.dateparse import parse_date

def import_customers():
    with open('sales/navision_data/customers.csv') as file:
        reader = csv.DictReader(file)
        for row in reader:
            customer = Customer.objects.update_or_create(
                customer_code=row['customer_code'],
                defaults={
                    "name": row['name'],
                    "city": row['city'],
                }
            )

def import_orders():
    with open('sales/navision_data/orders.csv') as file:
        reader = csv.DictReader(file)
        for row in reader:
            customer = Customer.objects.get(customer_code=row['customer_code'])
            order = SalesOrder.objects.update_or_create(
                order_no=row['order_no'],
                defaults={
                    "customer": customer,
                    "order_date": parse_date(row['order_date']),
                    "amount": row['amount'],
                }
            )