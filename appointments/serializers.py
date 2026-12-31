from rest_framework import serializers
from .models import Appointment


class AppointmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Appointment
        fields = [
            "id",
            "patient_name",
            "doctor_name",
            "department",
            "appointment_date",
            "appointment_time",
            "status",
            "notes",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "created_at", "updated_at"]

    def validate_patient_name(self, value):
        value = value.strip()
        if len(value) < 2:
            raise serializers.ValidationError("Patient name must be at least 2 characters.")
        return value

    def validate_doctor_name(self, value):
        value = value.strip()
        if len(value) < 2:
            raise serializers.ValidationError("Doctor name must be at least 2 characters.")
        return value