from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from rest_framework import viewsets

from .models import Machine, Maintenance, Complaint
from .filters import MachineFilter, MaintenanceFilter, ComplaintFilter
from .forms import MachineForm, MaintenanceForm, ComplaintForm
from .permissions import get_user_role, get_role_display_name
from .serializers import MachineSerializer, MaintenanceSerializer, ComplaintSerializer


def _get_accessible_querysets(user):
    """Возвращает доступные пользователю QuerySet'ы согласно его роли."""
    role = get_user_role(user)
    if role == 'MANAGER':
        return (
            Machine.objects.all(),
            Maintenance.objects.all(),
            Complaint.objects.all(),
        )
    elif role == 'SERVICE':
        machines = Machine.objects.filter(service_company=user)
        return (
            machines,
            Maintenance.objects.filter(machine__in=machines),
            Complaint.objects.filter(machine__in=machines),
        )
    elif role == 'CLIENT':
        machines = Machine.objects.filter(client=user)
        return (
            machines,
            Maintenance.objects.filter(machine__in=machines),
            Complaint.objects.filter(machine__in=machines),
        )
    return Machine.objects.none(), Maintenance.objects.none(), Complaint.objects.none()


def index(request):
    """Главная страница: поиск по зав. номеру для Гостя или 3 вкладки для Авторизованных."""
    if not request.user.is_authenticated:
        serial = request.GET.get('serial', '').strip()
        machine = None
        not_found = False
        if serial:
            machine = Machine.objects.filter(machine_serial_number__iexact=serial).first()
            if not machine:
                not_found = True
        return render(request, 'service_book/index.html', {
            'is_guest': True,
            'serial': serial,
            'machine': machine,
            'not_found': not_found,
        })

    role = get_user_role(request.user)
    active_tab = request.GET.get('tab', 'machines')
    machines_qs, maintenances_qs, complaints_qs = _get_accessible_querysets(request.user)

    # Сортировка по параметру ?sort=... или по умолчанию
    m_sort = request.GET.get('m_sort', '-shipping_date')
    t_sort = request.GET.get('t_sort', '-maintenance_date')
    c_sort = request.GET.get('c_sort', '-failure_date')

    machine_filter = MachineFilter(request.GET, queryset=machines_qs.order_by(m_sort))
    maintenance_filter = MaintenanceFilter(request.GET, queryset=maintenances_qs.order_by(t_sort))
    complaint_filter = ComplaintFilter(request.GET, queryset=complaints_qs.order_by(c_sort))

    context = {
        'is_guest': False,
        'role': role,
        'role_display': get_role_display_name(request.user),
        'active_tab': active_tab,
        'machine_filter': machine_filter,
        'maintenance_filter': maintenance_filter,
        'complaint_filter': complaint_filter,
        'can_add_machine': role == 'MANAGER',
        'can_add_maintenance': role in ('CLIENT', 'SERVICE', 'MANAGER'),
        'can_add_complaint': role in ('SERVICE', 'MANAGER'),
    }
    return render(request, 'service_book/index.html', context)


@login_required
def machine_detail(request, pk):
    machines_qs, _, _ = _get_accessible_querysets(request.user)
    machine = get_object_or_404(machines_qs, pk=pk)
    role = get_user_role(request.user)
    return render(request, 'service_book/machine_detail.html', {
        'machine': machine,
        'can_edit': role == 'MANAGER',
    })


@login_required
def maintenance_detail(request, pk):
    _, maintenances_qs, _ = _get_accessible_querysets(request.user)
    item = get_object_or_404(maintenances_qs, pk=pk)
    role = get_user_role(request.user)
    return render(request, 'service_book/maintenance_detail.html', {
        'item': item,
        'can_edit': role in ('CLIENT', 'SERVICE', 'MANAGER'),
    })


@login_required
def complaint_detail(request, pk):
    _, _, complaints_qs = _get_accessible_querysets(request.user)
    item = get_object_or_404(complaints_qs, pk=pk)
    role = get_user_role(request.user)
    return render(request, 'service_book/complaint_detail.html', {
        'item': item,
        'can_edit': role in ('SERVICE', 'MANAGER'),
    })


@login_required
def machine_edit(request, pk=None):
    role = get_user_role(request.user)
    if role != 'MANAGER':
        raise PermissionDenied
    instance = get_object_or_404(Machine, pk=pk) if pk else None
    form = MachineForm(request.POST or None, instance=instance)
    if form.is_valid():
        form.save()
        return redirect('/?tab=machines')
    return render(request, 'service_book/form.html', {
        'form': form,
        'title': 'Редактирование машины' if pk else 'Добавление новой машины',
    })


@login_required
def maintenance_edit(request, pk=None):
    role = get_user_role(request.user)
    if role not in ('CLIENT', 'SERVICE', 'MANAGER'):
        raise PermissionDenied
    machines_qs, maintenances_qs, _ = _get_accessible_querysets(request.user)
    instance = get_object_or_404(maintenances_qs, pk=pk) if pk else None
    form = MaintenanceForm(
        request.POST or None, instance=instance, available_machines=machines_qs
    )
    if form.is_valid():
        form.save()
        return redirect('/?tab=maintenances')
    return render(request, 'service_book/form.html', {
        'form': form,
        'title': 'Редактирование ТО' if pk else 'Внесение записи о ТО',
    })


@login_required
def complaint_edit(request, pk=None):
    role = get_user_role(request.user)
    if role not in ('SERVICE', 'MANAGER'):
        raise PermissionDenied
    machines_qs, _, complaints_qs = _get_accessible_querysets(request.user)
    instance = get_object_or_404(complaints_qs, pk=pk) if pk else None
    form = ComplaintForm(
        request.POST or None, instance=instance, available_machines=machines_qs
    )
    if form.is_valid():
        form.save()
        return redirect('/?tab=complaints')
    return render(request, 'service_book/form.html', {
        'form': form,
        'title': 'Редактирование рекламации' if pk else 'Внесение рекламации',
    })


# --- REST API ViewSets (Задание со звёздочкой) ---
class MachineViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = MachineSerializer

    def get_queryset(self):
        machines, _, _ = _get_accessible_querysets(self.request.user)
        return machines


class MaintenanceViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = MaintenanceSerializer

    def get_queryset(self):
        _, maintenances, _ = _get_accessible_querysets(self.request.user)
        return maintenances


class ComplaintViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = ComplaintSerializer

    def get_queryset(self):
        _, _, complaints = _get_accessible_querysets(self.request.user)
        return complaints
