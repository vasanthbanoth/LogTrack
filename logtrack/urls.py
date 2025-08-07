from django.urls import path
from tracking import views

urlpatterns = [
    path('track/', views.track_package, name='track_package'),
    path('packages/', views.PackageListView.as_view(), name='package_list'),
    path('packages/<int:pk>/', views.PackageDetailView.as_view(), name='package_detail'),
]