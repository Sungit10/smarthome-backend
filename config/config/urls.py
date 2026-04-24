from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework.authtoken.views import obtain_auth_token

from api.views import DeviceViewSet, SensorViewSet

router = DefaultRouter()
router.register(r'devices', DeviceViewSet)
router.register(r'sensors', SensorViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),

    # API routes
    path('api/', include(router.urls)),

    # 🔐 AUTH LOGIN
    path('api/login/', obtain_auth_token),
]