from django.db import models
from django.contrib.auth.models import User


class BaseDirectory(models.Model):
    """Абстрактный класс для всех справочников (название + описание)."""
    name = models.CharField(max_length=255, unique=True, verbose_name='Название')
    description = models.TextField(blank=True, verbose_name='Описание')

    class Meta:
        abstract = True
        ordering = ['name']

    def __str__(self):
        return self.name


class TechnicModel(BaseDirectory):
    class Meta(BaseDirectory.Meta):
        verbose_name = 'Модель техники'
        verbose_name_plural = 'Справочник: Модели техники'


class EngineModel(BaseDirectory):
    class Meta(BaseDirectory.Meta):
        verbose_name = 'Модель двигателя'
        verbose_name_plural = 'Справочник: Модели двигателей'


class TransmissionModel(BaseDirectory):
    class Meta(BaseDirectory.Meta):
        verbose_name = 'Модель трансмиссии'
        verbose_name_plural = 'Справочник: Модели трансмиссий'


class DriveAxleModel(BaseDirectory):
    class Meta(BaseDirectory.Meta):
        verbose_name = 'Модель ведущего моста'
        verbose_name_plural = 'Справочник: Модели ведущих мостов'


class SteerableAxleModel(BaseDirectory):
    class Meta(BaseDirectory.Meta):
        verbose_name = 'Модель управляемого моста'
        verbose_name_plural = 'Справочник: Модели управляемых мостов'


class MaintenanceType(BaseDirectory):
    class Meta(BaseDirectory.Meta):
        verbose_name = 'Вид ТО'
        verbose_name_plural = 'Справочник: Виды ТО'


class FailureNode(BaseDirectory):
    class Meta(BaseDirectory.Meta):
        verbose_name = 'Узел отказа'
        verbose_name_plural = 'Справочник: Узлы отказа'


class RecoveryMethod(BaseDirectory):
    class Meta(BaseDirectory.Meta):
        verbose_name = 'Способ восстановления'
        verbose_name_plural = 'Справочник: Способы восстановления'


class MaintenanceOrganization(BaseDirectory):
    """Организация, проводившая ТО (сервисная компания или 'Самостоятельно')."""
    class Meta(BaseDirectory.Meta):
        verbose_name = 'Организация, проводившая ТО'
        verbose_name_plural = 'Справочник: Организации, проводившие ТО'


class Machine(models.Model):
    """Сущность «Машина» (17 полей согласно ТЗ)."""
    machine_serial_number = models.CharField(
        max_length=100, unique=True, verbose_name='Зав. № машины'
    )
    technic_model = models.ForeignKey(
        TechnicModel, on_delete=models.PROTECT, verbose_name='Модель техники'
    )
    engine_model = models.ForeignKey(
        EngineModel, on_delete=models.PROTECT, verbose_name='Модель двигателя'
    )
    engine_serial_number = models.CharField(
        max_length=100, verbose_name='Зав. № двигателя'
    )
    transmission_model = models.ForeignKey(
        TransmissionModel, on_delete=models.PROTECT, verbose_name='Модель трансмиссии'
    )
    transmission_serial_number = models.CharField(
        max_length=100, verbose_name='Зав. № трансмиссии'
    )
    drive_axle_model = models.ForeignKey(
        DriveAxleModel, on_delete=models.PROTECT, verbose_name='Модель ведущего моста'
    )
    drive_axle_serial_number = models.CharField(
        max_length=100, verbose_name='Зав. № ведущего моста'
    )
    steerable_axle_model = models.ForeignKey(
        SteerableAxleModel, on_delete=models.PROTECT, verbose_name='Модель управляемого моста'
    )
    steerable_axle_serial_number = models.CharField(
        max_length=100, verbose_name='Зав. № управляемого моста'
    )
    supply_contract = models.CharField(
        max_length=255, verbose_name='Договор поставки №, дата'
    )
    shipping_date = models.DateField(verbose_name='Дата отгрузки с завода')
    consignee = models.CharField(
        max_length=255, verbose_name='Грузополучатель (конечный потребитель)'
    )
    delivery_address = models.CharField(
        max_length=255, verbose_name='Адрес поставки (эксплуатации)'
    )
    equipment = models.TextField(
        blank=True, verbose_name='Комплектация (доп. опции)'
    )
    client = models.ForeignKey(
        User,
        on_delete=models.PROTECT,
        related_name='client_machines',
        verbose_name='Клиент',
    )
    service_company = models.ForeignKey(
        User,
        on_delete=models.PROTECT,
        related_name='service_machines',
        verbose_name='Сервисная компания',
    )

    class Meta:
        verbose_name = 'Машина'
        verbose_name_plural = 'Машины'
        ordering = ['-shipping_date']  # Сортировка по умолчанию по дате отгрузки

    def __str__(self):
        return f'{self.technic_model} (№ {self.machine_serial_number})'


class Maintenance(models.Model):
    """Сущность «ТО» (8 полей согласно ТЗ)."""
    maintenance_type = models.ForeignKey(
        MaintenanceType, on_delete=models.PROTECT, verbose_name='Вид ТО'
    )
    maintenance_date = models.DateField(verbose_name='Дата проведения ТО')
    operating_time = models.PositiveIntegerField(verbose_name='Наработка, м/час')
    work_order_number = models.CharField(max_length=100, verbose_name='№ заказ-наряда')
    work_order_date = models.DateField(verbose_name='Дата заказ-наряда')
    maintenance_organization = models.ForeignKey(
        MaintenanceOrganization,
        on_delete=models.PROTECT,
        verbose_name='Организация, проводившая ТО',
    )
    machine = models.ForeignKey(
        Machine,
        on_delete=models.CASCADE,
        related_name='maintenances',
        verbose_name='Машина',
    )
    service_company = models.ForeignKey(
        User,
        on_delete=models.PROTECT,
        related_name='service_maintenances',
        verbose_name='Сервисная компания',
    )

    class Meta:
        verbose_name = 'ТО'
        verbose_name_plural = 'Техническое обслуживание (ТО)'
        ordering = ['-maintenance_date']  # Сортировка по умолчанию по дате ТО

    def __str__(self):
        return f'{self.maintenance_type} — {self.machine} ({self.maintenance_date})'


class Complaint(models.Model):
    """Сущность «Рекламации» (10 полей, включая расчётное время простоя)."""
    failure_date = models.DateField(verbose_name='Дата отказа')
    operating_time = models.PositiveIntegerField(verbose_name='Наработка, м/час')
    failure_node = models.ForeignKey(
        FailureNode, on_delete=models.PROTECT, verbose_name='Узел отказа'
    )
    failure_description = models.TextField(verbose_name='Описание отказа')
    recovery_method = models.ForeignKey(
        RecoveryMethod, on_delete=models.PROTECT, verbose_name='Способ восстановления'
    )
    used_spare_parts = models.TextField(
        blank=True, verbose_name='Используемые запасные части'
    )
    recovery_date = models.DateField(verbose_name='Дата восстановления')
    downtime = models.PositiveIntegerField(
        editable=False, default=0, verbose_name='Время простоя техники (дн.)'
    )
    machine = models.ForeignKey(
        Machine,
        on_delete=models.CASCADE,
        related_name='complaints',
        verbose_name='Машина',
    )
    service_company = models.ForeignKey(
        User,
        on_delete=models.PROTECT,
        related_name='service_complaints',
        verbose_name='Сервисная компания',
    )

    class Meta:
        verbose_name = 'Рекламация'
        verbose_name_plural = 'Рекламации'
        ordering = ['-failure_date']  # Сортировка по умолчанию по дате отказа

    def save(self, *args, **kwargs):
        if self.recovery_date and self.failure_date:
            delta = (self.recovery_date - self.failure_date).days
            self.downtime = max(delta, 0)
        super().save(*args, **kwargs)

    def __str__(self):
        return f'Рекламация по {self.machine} от {self.failure_date}'
