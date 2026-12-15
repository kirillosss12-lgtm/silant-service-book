from django.contrib import admin
from .models import (
    TechnicModel, EngineModel, TransmissionModel, DriveAxleModel,
    SteerableAxleModel, MaintenanceType, FailureNode, RecoveryMethod,
    MaintenanceOrganization, Machine, Maintenance, Complaint
)


class DirectoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'description')
    search_fields = ('name',)


admin.site.register(TechnicModel, DirectoryAdmin)
admin.site.register(EngineModel, DirectoryAdmin)
admin.site.register(TransmissionModel, DirectoryAdmin)
admin.site.register(DriveAxleModel, DirectoryAdmin)
admin.site.register(SteerableAxleModel, DirectoryAdmin)
admin.site.register(MaintenanceType, DirectoryAdmin)
admin.site.register(FailureNode, DirectoryAdmin)
admin.site.register(RecoveryMethod, DirectoryAdmin)
admin.site.register(MaintenanceOrganization, DirectoryAdmin)


@admin.register(Machine)
class MachineAdmin(admin.ModelAdmin):
    list_display = (
        'machine_serial_number', 'technic_model', 'shipping_date',
        'client', 'service_company'
    )
    list_filter = ('technic_model', 'engine_model', 'service_company')
    search_fields = ('machine_serial_number', 'consignee')


@admin.register(Maintenance)
class MaintenanceAdmin(admin.ModelAdmin):
    list_display = (
        'machine', 'maintenance_type', 'maintenance_date',
        'operating_time', 'service_company'
    )
    list_filter = ('maintenance_type', 'service_company')
    search_fields = ('machine__machine_serial_number', 'work_order_number')


@admin.register(Complaint)
class ComplaintAdmin(admin.ModelAdmin):
    list_display = (
        'machine', 'failure_date', 'failure_node',
        'recovery_date', 'downtime', 'service_company'
    )
    list_filter = ('failure_node', 'recovery_method', 'service_company')
    search_fields = ('machine__machine_serial_number',)