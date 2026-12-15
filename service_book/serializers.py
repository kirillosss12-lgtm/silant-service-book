from rest_framework import serializers
from .models import Machine, Maintenance, Complaint


class MachineSerializer(serializers.ModelSerializer):
    technic_model_name = serializers.CharField(source='technic_model.name', read_only=True)
    engine_model_name = serializers.CharField(source='engine_model.name', read_only=True)
    transmission_model_name = serializers.CharField(source='transmission_model.name', read_only=True)
    drive_axle_model_name = serializers.CharField(source='drive_axle_model.name', read_only=True)
    steerable_axle_model_name = serializers.CharField(source='steerable_axle_model.name', read_only=True)

    class Meta:
        model = Machine
        fields = '__all__'


class MaintenanceSerializer(serializers.ModelSerializer):
    maintenance_type_name = serializers.CharField(source='maintenance_type.name', read_only=True)
    machine_serial = serializers.CharField(source='machine.machine_serial_number', read_only=True)

    class Meta:
        model = Maintenance
        fields = '__all__'


class ComplaintSerializer(serializers.ModelSerializer):
    failure_node_name = serializers.CharField(source='failure_node.name', read_only=True)
    recovery_method_name = serializers.CharField(source='recovery_method.name', read_only=True)
    machine_serial = serializers.CharField(source='machine.machine_serial_number', read_only=True)

    class Meta:
        model = Complaint
        fields = '__all__'
