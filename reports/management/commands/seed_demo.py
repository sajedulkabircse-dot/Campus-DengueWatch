from django.core.management.base import BaseCommand

from accounts.models import RegisteredUser


class Command(BaseCommand):
    help = 'Create demo accounts'

    def handle(self, *args, **options):
        for email, name, role in [('admin@demo.com', 'Admin', 'ADMIN'),
                                  ('team@demo.com', 'Spray Team', 'AUTHORITY'),
                                  ('user@demo.com', 'Student', 'REGISTERED')]:
            if not RegisteredUser.objects.filter(email=email).exists():
                RegisteredUser.objects.create_user(
                    email, 'Demo@12345', full_name=name, role=role,
                    is_staff=role == 'ADMIN', is_superuser=role == 'ADMIN')
        self.stdout.write('Demo accounts ready.')
