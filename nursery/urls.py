# rooms/urls.py
from django.urls import path
from . import views

app_name = 'nursery'

urlpatterns = [
path('plants/', views.plant_list, name='plant_list'),
path('workshops/', views.workshop_list, name='workshop_list'),
path('plants/<int:id>/',views.plant_detail,name='plant_detail'),
path('workshops/<int:id>/',views.workshop_detail,name='workshop_detail'),
]
