from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Device, Sensor
from .serializers import DeviceSerializer, SensorSerializer


class DeviceViewSet(viewsets.ModelViewSet):
    queryset = Device.objects.all()
    serializer_class = DeviceSerializer
    permission_classes = [IsAuthenticated]  # 🔐 ADD THIS


class SensorViewSet(viewsets.ModelViewSet):
    queryset = Sensor.objects.all()
    serializer_class = SensorSerializer
    permission_classes = [IsAuthenticated]  # 🔐 ADD THIS