from django.urls import path
from . import views

urlpatterns = [
    #no need to fill the double quotes with posts because we arein the directory
    path('', views.posts_list),
    ]
