from django.shortcuts import render, redirect
from .import_navision import import_customers, import_orders
from .models import Customer, SalesOrder
from django.db.models import Sum
import datetime


def import_data(request):
    import_customers()
    import_orders()
    return redirect("dashboard")


def customers_list(request):
    customers = Customer.objects.all()
    return render(request, "customers.html", {"customers": customers})


def orders_list(request):
    orders = SalesOrder.objects.select_related("customer")
    return render(request, "orders.html", {"orders": orders})


def dashboard(request):
    total_sales = SalesOrder.objects.aggregate(Sum("amount"))["amount__sum"] or 0

    monthly_data = {}
    for order in SalesOrder.objects.all():
        month = order.order_date.strftime("%Y-%m")
        monthly_data[month] = monthly_data.get(month, 0) + float(order.amount)

    return render(request, "dashboard.html", {
        "total_sales": total_sales,
        "monthly_data": monthly_data
    })


from django.shortcuts import render

# Create your views here.
