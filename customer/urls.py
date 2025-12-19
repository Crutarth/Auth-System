from django.urls import path
from customer.views import customer_dashboard_view, customer_password_change_view

urlpatterns = [
    path('', customer_dashboard_view, name='dashboard'),
    path('password-change/', customer_password_change_view, name='password_change'),
]
