from rest_framework import viewsets

from .models import Doctor, ReviewDoctor, ScheduleDoctor, Specialization
from .serializers import (
    DoctorSerializer,
    ReviewDoctorSerializer,
    ScheduleDoctorSerializer,
    SpecializationSerializer,
)


class SpecializationViewSet(viewsets.ModelViewSet):
    queryset = Specialization.objects.all()
    serializer_class = SpecializationSerializer


class DoctorViewSet(viewsets.ModelViewSet):
    queryset = Doctor.objects.all().select_related('specialization').prefetch_related('clinics')
    serializer_class = DoctorSerializer


class ScheduleDoctorViewSet(viewsets.ModelViewSet):
    queryset = ScheduleDoctor.objects.all().select_related('doctor', 'weekday')
    serializer_class = ScheduleDoctorSerializer


class ReviewDoctorViewSet(viewsets.ModelViewSet):
    queryset = ReviewDoctor.objects.all().select_related('user', 'doctor')
    serializer_class = ReviewDoctorSerializer

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
