from django.contrib import admin
from .models import Appointment


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "patient_name",
        "doctor_name",
        "department",
        "appointment_date",
        "appointment_time",
        "status",
    )
    list_filter = ("status", "department", "appointment_date")
    search_fields = ("patient_name", "doctor_name")