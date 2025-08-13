from django.shortcuts import render
from .models import Division, District, Upazilla
from django.http import JsonResponse
# Create your views here.

def home(request):
    divisions = Division.objects.all()
    template = 'index.html'
    context={
        'divisions': divisions,
    }
    return render(request, template, context)

def get_districts(request, division_id):
    districts = District.objects.filter(division=division_id).values('id', 'title')
    districts = list(districts)
    return JsonResponse({'districts': districts})

def get_upazillas(request, district_id):
    upazillas = Upazilla.objects.filter(district=district_id).values('id', 'title')
    upazillas = list(upazillas)
    return JsonResponse({'upazillas': upazillas})