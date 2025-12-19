from django.urls import path
from seller.views import seller_dashboard_view

urlpatterns = [
    path('seller_dashboard/', seller_dashboard_view, name='seller_dashboard'),
]
