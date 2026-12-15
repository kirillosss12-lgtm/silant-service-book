from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'machines', views.MachineViewSet, basename='api-machines')
router.register(r'maintenances', views.MaintenanceViewSet, basename='api-maintenances')
router.register(r'complaints', views.ComplaintViewSet, basename='api-complaints')

urlpatterns = [
    path('', views.index, name='index'),
    path('machine/<int:pk>/', views.machine_detail, name='machine_detail'),
    path('machine/add/', views.machine_edit, name='machine_add'),
    path('machine/<int:pk>/edit/', views.machine_edit, name='machine_edit'),

    path('maintenance/<int:pk>/', views.maintenance_detail, name='maintenance_detail'),
    path('maintenance/add/', views.maintenance_edit, name='maintenance_add'),
    path('maintenance/<int:pk>/edit/', views.maintenance_edit, name='maintenance_edit'),

    path('complaint/<int:pk>/', views.complaint_detail, name='complaint_detail'),
    path('complaint/add/', views.complaint_edit, name='complaint_add'),
    path('complaint/<int:pk>/edit/', views.complaint_edit, name='complaint_edit'),

    path('api/', include(router.urls)),
]
