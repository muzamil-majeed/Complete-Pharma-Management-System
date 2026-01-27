from django.contrib import admin
from .models import User , MedicineModel
from django.contrib.auth.admin import UserAdmin

# Register your models here.

class CustomUserAdmin(UserAdmin):
    model = User
    fieldsets = UserAdmin.fieldsets + (
        ('Role', {'fields': ('role',)}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Role', {'fields': ('role',)}),
    )

class MedicineAdmin(admin.ModelAdmin):
    list_display = ("name", "quantity", "price", "expiry_date")
    list_filter = ("company",)
    search_fields = ("name","company")

admin.site.register(User, CustomUserAdmin)
admin.site.register(MedicineModel,MedicineAdmin)