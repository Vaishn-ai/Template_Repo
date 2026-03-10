from django.urls import path
from . import views

urlpatterns = [

    path('buy/<int:id>/', views.place_order, name="place_order"),

]