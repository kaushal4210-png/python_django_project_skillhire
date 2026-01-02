from django.urls import path
from .views import dashboard, home

urlpatterns = [
    path('', home, name='home'),        # 👈 HOME PAGE
    path('dashboard/', dashboard, name='dashboard'),
]
