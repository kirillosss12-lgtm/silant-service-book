from allauth.account.adapter import DefaultAccountAdapter


class NoSignupAccountAdapter(DefaultAccountAdapter):
    """Запрещаем самостоятельную регистрацию пользователей согласно ТЗ."""
    def is_open_for_signup(self, request):
        return False
