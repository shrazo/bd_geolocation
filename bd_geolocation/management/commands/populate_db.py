# your_app/management/commands/say_hello.py
from django.core.management.base import BaseCommand
from datetime import datetime
from bangladesh import get_divisions, get_districts, get_upazilas
from bd_geolocation.models import Division, District, Upazilla

class Command(BaseCommand):
    help = 'Populate DB with divisions, districts and upazillas of Bangladesh'

    def populate_divisions(self):
        divs = Division.objects.all()
        if len(divs)>0:
            for div in divs:
                div.delete()
        divisions = get_divisions()
        for div in divisions['divisions']:
            Division.objects.create(uid=div['id'], title=div['name'])
    
    def populate_districts(self):
        dists = District.objects.all()
        if len(dists)>0:
            for dist in dists:
                dist.delete()
        dists = get_districts()
        # print(dists['districts'])
        for dist in dists['districts']:
            div = Division.objects.filter(uid=dist['division_id']).first()
            # print(div.id, ':', dist['name'])
            District.objects.create(uid=dist['id'], title=dist['name'], division=div)

    def populate_upazilla(self):
        upazillas = Upazilla.objects.all()
        if len(upazillas)>0:
            for upazilla in upazillas:
                upazilla.delete()
        upazillas = get_upazilas()
        # print(upazillas['upazilas'])
        for upazilla in upazillas['upazilas']:
            dist = District.objects.filter(uid=upazilla['district_id']).first()
            # print(dist.title, '>', upazilla['name'])
            div = Division.objects.filter(id=dist.division.id).first()
            # print(div.title, '>', dist.title, '>', upazilla['name'])
            Upazilla.objects.create(uid=upazilla['id'], title=upazilla['name'], division=div, district=dist)
        
    def handle(self, *args, **options):
        try:
            self.populate_divisions()
            self.stdout.write(self.style.SUCCESS("Divisions are added"))

            self.populate_districts()
            self.stdout.write(self.style.SUCCESS("Districts are added"))

            self.populate_upazilla()
            self.stdout.write(self.style.SUCCESS("Upazillas are added"))
        except Exception as e:
            self.stdout.write(self.style.ERROR(e))
        
        self.stdout.write(f"------ FINISHED --------")