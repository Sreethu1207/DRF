from django.urls import path

from drfapp import views

urlpatterns = [
    path('',views.index,name='index')
]