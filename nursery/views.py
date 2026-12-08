from django.shortcuts import render, get_object_or_404
from .models import Plant,Workshop

# Create your views here.
def plant_list(request):
    plants = Plant.objects.order_by('name')
    return render(request, 'plants/plant_list.html', {'plants': plants})
def workshop_list(request):
    workshops = Workshop.objects.order_by('held_on')
    return render(request, 'workshops/workshop_list.html', {'workshops': workshops})
def plant_detail(request, id):
    plant = get_object_or_404(Plant, id=id)
    return render(request, 'plants/plant_detail.html', {'plant': plant})
def workshop_detail(request, id):
    workshop = get_object_or_404(Workshop, id=id)
    return render(request, 'workshops/workshop_detail.html', {'workshop': workshop})