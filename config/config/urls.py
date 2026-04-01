from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from api.views import DeviceViewSet, SensorViewSet

router = DefaultRouter()
router.register(r'devices', DeviceViewSet)
router.register(r'sensors', SensorViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
]