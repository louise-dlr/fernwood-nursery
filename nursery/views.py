from django.shortcuts import render, get_object_or_404
from .models import Plant,Workshop

# Create your views here.
def plant_list(request):
    plants = Plant.objects.order_by('name')
    return render(request, 'plants/plant_list.html', {'nursery': plants})
def workshop_list(request):
    workshops = Workshop.objects.order_by('date')
    return render(request, 'workshops/workshop_list.html', {'nursery': workshops})
def plant_detail(request, id):
    plant = get_object_or_404(Plant, id=id)
    return render(request, 'plants/plant_detail.html', {'nursery': plant})
def workshop_detail(request, id):
    workshop = get_object_or_404(Workshop, id=id)
    return render(request, 'workshops/workshop_detail.html', {'nursery': workshop})