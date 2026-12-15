def get_user_role(user):
    if not user.is_authenticated:
        return 'GUEST'
    if user.is_superuser or user.groups.filter(name='Менеджер').exists():
        return 'MANAGER'
    if user.groups.filter(name='Сервисная организация').exists():
        return 'SERVICE'
    if user.groups.filter(name='Клиент').exists():
        return 'CLIENT'
    return 'GUEST'


def get_role_display_name(user):
    role = get_user_role(user)
    mapping = {
        'MANAGER': f'Менеджер ({user.get_full_name() or user.username})',
        'SERVICE': f'Сервисная организация ({user.get_full_name() or user.username})',
        'CLIENT': f'Клиент ({user.get_full_name() or user.username})',
    }
    return mapping.get(role, 'Гость')
