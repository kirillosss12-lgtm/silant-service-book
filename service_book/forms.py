from django import forms
from .models import Machine, Maintenance, Complaint


class MachineForm(forms.ModelForm):
    class Meta:
        model = Machine
        fields = '__all__'
        widgets = {
            'shipping_date': forms.DateInput(attrs={'type': 'date'}),
        }


class MaintenanceForm(forms.ModelForm):
    class Meta:
        model = Maintenance
        fields = '__all__'
        widgets = {
            'maintenance_date': forms.DateInput(attrs={'type': 'date'}),
            'work_order_date': forms.DateInput(attrs={'type': 'date'}),
        }

    def __init__(self, *args, available_machines=None, **kwargs):
        super().__init__(*args, **kwargs)
        if available_machines is not None:
            self.fields['machine'].queryset = available_machines


class ComplaintForm(forms.ModelForm):
    class Meta:
        model = Complaint
        fields = '__all__'
        widgets = {
            'failure_date': forms.DateInput(attrs={'type': 'date'}),
            'recovery_date': forms.DateInput(attrs={'type': 'date'}),
        }

    def __init__(self, *args, available_machines=None, **kwargs):
        super().__init__(*args, **kwargs)
        if available_machines is not None:
            self.fields['machine'].queryset = available_machines
