from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from catalog.models import Product


class Command(BaseCommand):
    help = 'Создаёт группу "Модератор продуктов" с правами'

    def handle(self, *args, **options):
        # Создаём группу
        group, created = Group.objects.get_or_create(name='Модератор продуктов')
        if created:
            self.stdout.write('✅ Группа "Модератор продуктов" создана')
        else:
            self.stdout.write('ℹ️ Группа "Модератор продуктов" уже существует')

        # Получаем ContentType для модели Product
        content_type = ContentType.objects.get_for_model(Product)

        # Право на отмену публикации
        perm_unpublish, _ = Permission.objects.get_or_create(
            codename='can_unpublish_product',
            name='Может отменять публикацию продукта',
            content_type=content_type,
        )
        group.permissions.add(perm_unpublish)

        # Право на удаление продукта
        perm_delete = Permission.objects.get(
            codename='delete_product',
            content_type=content_type,
        )
        group.permissions.add(perm_delete)

        group.save()
        self.stdout.write(self.style.SUCCESS('✅ Права добавлены в группу'))
