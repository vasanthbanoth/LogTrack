from django.db import models

class Delivery(models.Model):
    tracking_number = models.CharField(max_length=100, unique=True)
    origin = models.CharField(max_length=255)
    destination = models.CharField(max_length=255)
    status = models.CharField(max_length=50)
    estimated_delivery_time = models.DateTimeField()
    actual_delivery_time = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.tracking_number} - {self.status}"

class Route(models.Model):
    delivery = models.ForeignKey(Delivery, related_name='routes', on_delete=models.CASCADE)
    location = models.CharField(max_length=255)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Route for {self.delivery.tracking_number} at {self.timestamp}"

class Resource(models.Model):
    name = models.CharField(max_length=100)
    quantity = models.IntegerField()
    delivery = models.ManyToManyField(Delivery, related_name='resources')

    def __str__(self):
        return self.name

class PredictiveModel(models.Model):
    model_name = models.CharField(max_length=100)
    accuracy = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.model_name