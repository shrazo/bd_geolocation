from django.contrib import admin
from .models import Division, District, Upazilla
# Register your models here.
@admin.register(Division)
class DivisionAdmin(admin.ModelAdmin):
    list_display=['title', 'uid', 'id']
    search_fields=['title', 'uid']

@admin.register(District)
class DistrictAdmin(admin.ModelAdmin):
    list_display=['title', 'division', 'uid']
    search_fields=['title', 'uid']
    list_filter=['division', ]

@admin.register(Upazilla)
class UpazillaAdmin(admin.ModelAdmin):
    list_display=['title', 'district', 'division', 'uid']
    search_fields=['title', 'uid']
    list_filter=['division', 'district']