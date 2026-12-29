from django.contrib import admin
from .models import House


@admin.register(House)
class HouseAdmin(admin.ModelAdmin):
    list_display = ('title', 'location', 'price', 'bedrooms', 'created_at')
    search_fields = ('title', 'location')