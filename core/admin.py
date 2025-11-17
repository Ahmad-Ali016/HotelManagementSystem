from django.contrib import admin
from .models import Hotel, RoomType, Room

@admin.register(Hotel)
class HotelAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'location', 'business_email', 'phone', 'description', 'created_at', 'updated_at')
    search_fields = ('name', 'location')

@admin.register(RoomType)
class RoomTypeAdmin(admin.ModelAdmin):
    list_display = ('id', 'hotel', 'name', 'base_price', 'max_guests', 'created_at', 'updated_at')
    search_fields = ('name', 'description')
    list_filter = ('hotel',)

@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ('id', 'room_number', 'room_type', 'floor', 'is_active', 'status', 'created_at', 'updated_at')
    search_fields = ('room_number', 'floor')
    list_filter = ('floor', 'room_type')
