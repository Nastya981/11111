from django.core.management.base import BaseCommand
from catalog.models import Category, Product
import json


class Command(BaseCommand):
    help = 'Загружает тестовые данные из фикстур'

    def handle(self, *args, **options):
        # Удаляем существующие данные
        Product.objects.all().delete()
        Category.objects.all().delete()
        self.stdout.write('🗑️ Старые данные удалены')

        # Загружаем категории
        with open('fixtures/categories.json', 'r', encoding='utf-8') as f:
            categories_data = json.load(f)
            for item in categories_data:
                fields = item['fields']
                Category.objects.create(**fields)
        self.stdout.write('✅ Категории загружены')

        # Загружаем продукты
        with open('fixtures/products.json', 'r', encoding='utf-8') as f:
            products_data = json.load(f)
            for item in products_data:
                fields = item['fields']
                category = Category.objects.get(id=fields['category'])
                Product.objects.create(
                    name=fields['name'],
                    description=fields.get('description', ''),
                    price=fields['price'],
                    category=category
                )
        self.stdout.write('✅ Продукты загружены')
        self.stdout.write(self.style.SUCCESS('🎉 Данные успешно загружены!'))
