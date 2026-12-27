from django.contrib import admin

from core.models import RoomType,Room,Booking

# Register your models here.

admin.site.register(RoomType)
admin.site.register(Room)
admin.site.register(Booking)
