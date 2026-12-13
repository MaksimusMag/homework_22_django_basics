from django.core.management.base import BaseCommand
from django.core.management import call_command
from catalog.models import Category, Product


class Command(BaseCommand):
    help = "Загружает тестовые данные из фикстур после очистки БД"

    def handle(self, *args, **options):
        self.stdout.write("Очистка существующих данных...")
        Product.objects.all().delete()
        Category.objects.all().delete()
        self.stdout.write(self.style.SUCCESS("Данные очищены"))

        self.stdout.write("Загрузка категорий из фикстуры...")
        call_command("loaddata", "categories.json", verbosity=0)
        self.stdout.write(self.style.SUCCESS("Категории загружены"))

        self.stdout.write("Загрузка продуктов из фикстуры...")
        call_command("loaddata", "products.json", verbosity=0)
        self.stdout.write(self.style.SUCCESS("Продукты загружены"))

        self.stdout.write(
            self.style.SUCCESS(
                f"Всего категорий: {Category.objects.count()}, "
                f"продуктов: {Product.objects.count()}"
            )
        )
