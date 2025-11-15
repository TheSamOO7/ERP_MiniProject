from django.urls import path
from . import views
urlpatterns = [
    path("import/", views.import_data, name="import_data"),
    path("customers/", views.customers_list, name="customers"),
    path("orders/", views.orders_list, name="orders"),
    path("dashboard/", views.dashboard, name="dashboard"),
]