from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name="home"),

    path('templates/', views.template_list, name="templates"),

    path('template/<int:id>/', views.template_detail, name="template_detail"),

]