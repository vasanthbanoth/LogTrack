from django.shortcuts import render
from rest_framework import viewsets
from .models import Delivery
from .serializers import DeliverySerializer

class DeliveryViewSet(viewsets.ModelViewSet):
    queryset = Delivery.objects.all()
    serializer_class = DeliverySerializer

    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)
        return render(request, 'tracking/delivery_list.html', {'deliveries': serializer.data})

    def retrieve(self, request, pk=None):
        queryset = self.get_queryset()
        delivery = self.get_object()
        serializer = self.get_serializer(delivery)
        return render(request, 'tracking/delivery_detail.html', {'delivery': serializer.data})