from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission, User
from django.contrib.contenttypes.models import ContentType
from service_book.models import (
    TechnicModel, EngineModel, TransmissionModel, DriveAxleModel,
    SteerableAxleModel, MaintenanceType, FailureNode, RecoveryMethod,
    MaintenanceOrganization, Machine, Maintenance, Complaint
)


class Command(BaseCommand):
    help = 'Автоматическое создание групп доступа, прав и тестовых пользователей'

    def handle(self, *args, **options):
        # 1. Создаём 3 группы
        client_group, _ = Group.objects.get_or_create(name='Клиент')
        service_group, _ = Group.objects.get_or_create(name='Сервисная организация')
        manager_group, _ = Group.objects.get_or_create(name='Менеджер')

        # 2. Выдаём права для группы "Клиент" (просмотр всего + добавление/изменение ТО)
        client_perms = Permission.objects.filter(
            content_type__app_label='service_book',
            codename__startswith='view_'
        ) | Permission.objects.filter(
            content_type=ContentType.objects.get_for_model(Maintenance),
            codename__in=['add_maintenance', 'change_maintenance']
        )
        client_group.permissions.set(client_perms)

        # 3. Выдаём права для "Сервисная организация" (просмотр всего + добавление/изменение ТО и Рекламаций)
        service_perms = Permission.objects.filter(
            content_type__app_label='service_book',
            codename__startswith='view_'
        ) | Permission.objects.filter(
            content_type__in=[
                ContentType.objects.get_for_model(Maintenance),
                ContentType.objects.get_for_model(Complaint),
            ],
            codename__in=[
                'add_maintenance', 'change_maintenance',
                'add_complaint', 'change_complaint'
            ]
        )
        service_group.permissions.set(service_perms)

        # 4. Выдаём полные права для группы "Менеджер" на все модели приложения service_book
        manager_perms = Permission.objects.filter(content_type__app_label='service_book')
        manager_group.permissions.set(manager_perms)

        # 5. Создаём тестовых пользователей для каждой роли
        users_data = [
            ('manager', 'Silant2026!', 'Менеджер ЧЗСА', manager_group, True),
            ('service_org', 'Silant2026!', 'ООО Промышленная техника (Сервис)', service_group, False),
            ('client_1', 'Silant2026!', 'ООО МПК (Клиент)', client_group, False),
        ]

        for username, password, first_name, group, is_staff in users_data:
            user, created = User.objects.get_or_create(username=username)
            user.set_password(password)
            user.first_name = first_name
            user.is_staff = is_staff
            user.save()
            user.groups.set([group])

        self.stdout.write(self.style.SUCCESS(
            'Готово! Группы и тестовые пользователи созданы:\n'
            ' - manager / Silant2026! (Менеджер, есть доступ в /admin/)\n'
            ' - service_org / Silant2026! (Сервисная организация)\n'
            ' - client_1 / Silant2026! (Клиент)'
        ))
