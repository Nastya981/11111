from django.core.cache import cache
from catalog.models import Product, Category


def get_products_by_category(category_id):
    """
    Возвращает список продуктов в указанной категории
    с использованием низкоуровневого кеширования
    """
    cache_key = f'category_{category_id}'
    products = cache.get(cache_key)

    if products is None:
        print(f'💾 Кеш для категории {category_id} не найден, загружаем из БД')
        try:
            category = Category.objects.get(id=category_id)
            products = Product.objects.filter(category=category, is_published=True)
            cache.set(cache_key, products, 60)
        except Category.DoesNotExist:
            products = []
    else:
        print(f'✅ Данные из кеша для категории {category_id}')

    return products
