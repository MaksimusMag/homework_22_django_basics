from django.core.management.base import BaseCommand
from catalog.models import Category, Product


class Command(BaseCommand):
    help = 'Заполнение каталога тестовыми данными'

    def handle(self, *args, **options):
        self.stdout.write('Очистка существующих данных...')
        Product.objects.all().delete()
        Category.objects.all().delete()
        self.stdout.write(self.style.SUCCESS('Данные очищены'))

        # Создание категорий
        electronics = Category.objects.create(name='Электроника', description='Гаджеты и техника')
        clothes = Category.objects.create(name='Одежда', description='Мужская и женская одежда')

        self.stdout.write(self.style.SUCCESS('Категории созданы'))

        # Создание продуктов
        Product.objects.create(
            name='Смартфон XYZ',
            description='Мощный смартфон с отличной камерой',
            price=29990,
            category=electronics
        )
        Product.objects.create(
            name='Футболка Basic',
            description='Хлопковая футболка на каждый день',
            price=990,
            category=clothes
        )

        self.stdout.write(self.style.SUCCESS('Продукты созданы'))
        self.stdout.write(f'Всего категорий: {Category.objects.count()}, продуктов: {Product.objects.count()}')
