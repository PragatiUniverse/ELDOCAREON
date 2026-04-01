from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, EldoProfile, CaretakerProfile

class CustomUserAdmin(UserAdmin):
    model = CustomUser
    list_display = ['username', 'email', 'role', 'is_staff']
    fieldsets = UserAdmin.fieldsets + (
        (None, {'fields': ('role', 'phone', 'profile_pic')}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        (None, {'fields': ('role', 'phone', 'profile_pic')}),
    )

admin.site.register(CustomUser, CustomUserAdmin)
admin.site.register(EldoProfile)
admin.site.register(CaretakerProfile)
