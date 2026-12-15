from datetime import date
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from service_book.models import (
    TechnicModel, EngineModel, TransmissionModel, DriveAxleModel,
    SteerableAxleModel, MaintenanceType, FailureNode, RecoveryMethod,
    MaintenanceOrganization, Machine, Maintenance, Complaint
)

class Command(BaseCommand):
    help = 'Заполнение базы тестовыми данными ЧЗСА Силант'

    def handle(self, *args, **options):
        client_user = User.objects.filter(username='client_1').first()
        service_user = User.objects.filter(username='service_org').first()

        if not client_user or not service_user:
            self.stdout.write(self.style.ERROR(
                'Сначала выполни: python manage.py init_roles'
            ))
            return

        # 1. Справочники с подробными описаниями (важно для детальных страниц!)
        tm1, _ = TechnicModel.objects.get_or_create(
            name='ПД 1,5',
            defaults={'description': 'Вилочный дизельный погрузчик грузоподъёмностью 1,5 тонны, высота подъёма 3000 мм.'}
        )
        tm2, _ = TechnicModel.objects.get_or_create(
            name='ПД 2,5',
            defaults={'description': 'Универсальный дизельный вилочный погрузчик повышенной проходимости, г/п 2,5 тонны.'}
        )

        em1, _ = EngineModel.objects.get_or_create(
            name='Kubota V2403',
            defaults={'description': 'Четырёхцилиндровый дизельный двигатель жидкостного охлаждения, 49 л.с.'}
        )
        em2, _ = EngineModel.objects.get_or_create(
            name='ММЗ Д-243',
            defaults={'description': 'Надёжный дизельный двигатель Минского моторного завода, 81 л.с.'}
        )

        tr1, _ = TransmissionModel.objects.get_or_create(
            name='10VA-00001',
            defaults={'description': 'Гидромеханическая автоматическая трансмиссия с реверсом.'}
        )
        tr2, _ = TransmissionModel.objects.get_or_create(
            name='HF30030',
            defaults={'description': 'Усиленная гидростатическая трансмиссия для тяжёлых условий.'}
        )

        da1, _ = DriveAxleModel.objects.get_or_create(
            name='20VA-00001',
            defaults={'description': 'Ведущий мост с многодисковыми тормозами в масляной ванне.'}
        )
        sa1, _ = SteerableAxleModel.objects.get_or_create(
            name='VS20-00001',
            defaults={'description': 'Управляемый мост с гидроцилиндром двойного действия.'}
        )

        mt1, _ = MaintenanceType.objects.get_or_create(
            name='ТО-0 (50 м/час)',
            defaults={'description': 'Первичное обкаточное ТО: замена масла в ДВС и масляного фильтра, протяжка крепежа.'}
        )
        mt2, _ = MaintenanceType.objects.get_or_create(
            name='ТО-1 (250 м/час)',
            defaults={'description': 'Плановое ТО: замена моторного масла, фильтров топлива и воздуха, диагностика гидравлики.'}
        )

        fn1, _ = FailureNode.objects.get_or_create(
            name='Двигатель',
            defaults={'description': 'Силовая установка и система питания/охлаждения двигателя.'}
        )
        fn2, _ = FailureNode.objects.get_or_create(
            name='Управляемый мост',
            defaults={'description': 'Элементы рулевого управления, ступицы и шкворневые узлы.'}
        )

        rm1, _ = RecoveryMethod.objects.get_or_create(
            name='Замена узла',
            defaults={'description': 'Полная замена вышедшего из строя агрегата или узла на новый по гарантии.'}
        )
        rm2, _ = RecoveryMethod.objects.get_or_create(
            name='Ремонт с заменой комплектующих',
            defaults={'description': 'Разборка узла и замена изношенных РТИ, подшипников или датчиков.'}
        )

        mo1, _ = MaintenanceOrganization.objects.get_or_create(
            name='ООО Промышленная техника',
            defaults={'description': 'Официальный дилер и авторизованный сервисный центр ЧЗСА.'}
        )
        mo2, _ = MaintenanceOrganization.objects.get_or_create(
            name='Самостоятельно',
            defaults={'description': 'ТО проведено силами собственной сервисной службы эксплуатанта.'}
        )

        # 2. Машины (проверь поиск Гостя по номерам 0017 и 0024!)
        m1, _ = Machine.objects.get_or_create(
            machine_serial_number='0017',
            defaults={
                'technic_model': tm1,
                'engine_model': em1,
                'engine_serial_number': '7KG1284',
                'transmission_model': tr1,
                'transmission_serial_number': '21H0452',
                'drive_axle_model': da1,
                'drive_axle_serial_number': '21D0911',
                'steerable_axle_model': sa1,
                'steerable_axle_serial_number': '21S0334',
                'supply_contract': 'Договор № 14/25 от 10.02.2025',
                'shipping_date': date(2025, 3, 15),
                'consignee': 'ООО МПК',
                'delivery_address': 'г. Сарапул, ул. Промышленная, д. 12',
                'equipment': 'Отопитель кабины, проблесковый маячок, вилы 1200 мм',
                'client': client_user,
                'service_company': service_user,
            }
        )

        m2, _ = Machine.objects.get_or_create(
            machine_serial_number='0024',
            defaults={
                'technic_model': tm2,
                'engine_model': em2,
                'engine_serial_number': '845920',
                'transmission_model': tr2,
                'transmission_serial_number': '22H0881',
                'drive_axle_model': da1,
                'drive_axle_serial_number': '22D0119',
                'steerable_axle_model': sa1,
                'steerable_axle_serial_number': '22S0740',
                'supply_contract': 'Договор № 29/25 от 02.04.2025',
                'shipping_date': date(2025, 5, 20),
                'consignee': 'ООО МПК',
                'delivery_address': 'г. Ижевск, Воткинское шоссе, д. 170',
                'equipment': 'Стандартная комплектация, каретка бокового смещения',
                'client': client_user,
                'service_company': service_user,
            }
        )

        # 3. Записи о ТО
        Maintenance.objects.get_or_create(
            machine=m1,
            maintenance_type=mt1,
            defaults={
                'maintenance_date': date(2025, 4, 10),
                'operating_time': 52,
                'work_order_number': 'ЗН-00142',
                'work_order_date': date(2025, 4, 10),
                'maintenance_organization': mo1,
                'service_company': service_user,
            }
        )

        Maintenance.objects.get_or_create(
            machine=m2,
            maintenance_type=mt2,
            defaults={
                'maintenance_date': date(2025, 7, 18),
                'operating_time': 248,
                'work_order_number': 'ЗН-00219',
                'work_order_date': date(2025, 7, 18),
                'maintenance_organization': mo2,
                'service_company': service_user,
            }
        )

        # 4. Рекламации
        Complaint.objects.get_or_create(
            machine=m1,
            failure_date=date(2025, 6, 1),
            defaults={
                'operating_time': 140,
                'failure_node': fn2,
                'failure_description': 'Течь рабочей жидкости по штоку гидроцилиндра управляемого моста.',
                'recovery_method': rm2,
                'used_spare_parts': 'Ремкомплект гидроцилиндра VS20-РК',
                'recovery_date': date(2025, 6, 4),
                'service_company': service_user,
            }
        )

        self.stdout.write(self.style.SUCCESS(
            'База успешно заполнена! Проверь поиск Гостя по номерам 0017 и 0024.'
        ))
