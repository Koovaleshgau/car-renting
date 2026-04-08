from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.login, name='login'),
    path('cars/', views.cars, name='cars'),
    path('booking/', views.booking, name='booking'),
    path('payment/<int:booking_id>/', views.payment, name='payment'),
    path('history/', views.history, name='history'),
    path('review/<int:car_id>/', views.review, name='review'),
    path('logout/', views.logout, name='logout'),
]