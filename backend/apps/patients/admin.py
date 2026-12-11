from django.contrib import admin
from .models import PatientProfile


@admin.register(PatientProfile)
class PatientProfileAdmin(admin.ModelAdmin):
    list_display = (
        "user",
        "date_of_birth",
        "phone",
        "created_at",
    )

    search_fields = (
        "user__email",
        "phone",
    )

    list_filter = ("created_at",)