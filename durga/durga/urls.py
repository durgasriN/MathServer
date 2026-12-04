from django.contrib import admin
from django.urls import path
from myapp import views

urlpatterns = [
    path('',views.churnrate,name='calculate_churnrate')
]