from rest_framework import filters, viewsets
from .models import Appointment
from .serializers import AppointmentSerializer


class AppointmentViewSet(viewsets.ModelViewSet):
    serializer_class = AppointmentSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ["patient_name", "doctor_name", "department"]

    def get_queryset(self):
        queryset = Appointment.objects.all()
        status_param = self.request.query_params.get("status")
        if status_param:
            queryset = queryset.filter(status=status_param.lower())
        return queryset