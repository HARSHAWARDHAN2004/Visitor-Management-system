# urls.py

from django.urls import path
from . import views

urlpatterns = [

    path('', views.visitor_list, name='visitor_list'),
    
    path('visitors/', views.visitor_list, name='visitor_list'),

    path(
        'create/',
        views.create_visitor,
        name='create_visitor'
    ),

    path(
        'update/<int:id>/',
        views.update_visitor,
        name='update_visitor'
    ),

    path(
        'delete/<int:id>/',
        views.delete_visitor,
        name='delete_visitor'
    ),

]