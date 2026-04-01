from django.db import models

class Device(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    status = models.BooleanField(default=False)  # ON/OFF

    def __str__(self):
        return self.name


class Sensor(models.Model):
    device = models.ForeignKey(Device, on_delete=models.CASCADE)
    temperature = models.FloatField()
    humidity = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.device.name} - {self.temperature}°C"