import django_filters
from .models import Machine, Maintenance, Complaint


class MachineFilter(django_filters.FilterSet):
    class Meta:
        model = Machine
        fields = [
            'technic_model',
            'engine_model',
            'transmission_model',
            'steerable_axle_model',
            'drive_axle_model',
        ]


class MaintenanceFilter(django_filters.FilterSet):
    machine__machine_serial_number = django_filters.CharFilter(
        lookup_expr='icontains', label='Зав. № машины'
    )

    class Meta:
        model = Maintenance
        fields = [
            'maintenance_type',
            'machine__machine_serial_number',
            'service_company',
        ]


class ComplaintFilter(django_filters.FilterSet):
    class Meta:
        model = Complaint
        fields = [
            'failure_node',
            'recovery_method',
            'service_company',
        ]
