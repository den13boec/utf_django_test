from django.core.management.base import BaseCommand

from food.models import Food, FoodCategory


class Command(BaseCommand):
    help = 'Seed test data for Food API'

    def handle(self, *args, **options):
        Food.objects.filter(
            internal_code__in=[100, 200, 300, 400, 500, 600, 700, 800, 900],
        ).delete()

        FoodCategory.objects.filter(
            name_ru__in=[
                'Напитки',
                'Выпечка',
                'Скрытая категория',
                'Пустая категория',
                'Допы',
            ],
        ).delete()

        drinks = FoodCategory.objects.create(
            name_ru='Напитки',
            name_en=None,
            name_ch=None,
            order_id=10,
        )

        bakery = FoodCategory.objects.create(
            name_ru='Выпечка',
            name_en=None,
            name_ch=None,
            order_id=20,
        )

        additions = FoodCategory.objects.create(
            name_ru='Допы',
            name_en=None,
            name_ch=None,
            order_id=30,
        )

        hidden = FoodCategory.objects.create(
            name_ru='Скрытая категория',
            name_en=None,
            name_ch=None,
            order_id=40,
        )

        FoodCategory.objects.create(
            name_ru='Пустая категория',
            name_en=None,
            name_ch=None,
            order_id=50,
        )

        tea = Food.objects.create(
            category=drinks,
            is_vegan=False,
            is_special=False,
            code=1,
            internal_code=100,
            name_ru='Чай',
            description_ru='Чай 100 гр',
            description_en=None,
            description_ch=None,
            cost='100.00',
            is_publish=True,
        )

        cola = Food.objects.create(
            category=drinks,
            is_vegan=False,
            is_special=False,
            code=2,
            internal_code=200,
            name_ru='Кола',
            description_ru='Кола',
            description_en=None,
            description_ch=None,
            cost='250.00',
            is_publish=True,
        )

        sprite = Food.objects.create(
            category=drinks,
            is_vegan=False,
            is_special=False,
            code=3,
            internal_code=300,
            name_ru='Спрайт',
            description_ru='Спрайт',
            description_en=None,
            description_ch=None,
            cost='300.00',
            is_publish=True,
        )

        baikal = Food.objects.create(
            category=drinks,
            is_vegan=False,
            is_special=False,
            code=4,
            internal_code=400,
            name_ru='Байкал',
            description_ru='Байкал',
            description_en=None,
            description_ch=None,
            cost='350.00',
            is_publish=True,
        )

        croissant = Food.objects.create(
            category=bakery,
            is_vegan=False,
            is_special=True,
            code=5,
            internal_code=500,
            name_ru='Круассан',
            description_ru='Слоёная выпечка',
            description_en=None,
            description_ch=None,
            cost='180.00',
            is_publish=True,
        )

        sugar = Food.objects.create(
            category=additions,
            is_vegan=True,
            is_special=False,
            code=8,
            internal_code=800,
            name_ru='Сахар',
            description_ru='Порция сахара',
            description_en=None,
            description_ch=None,
            cost='10.00',
            is_publish=True,
        )

        honey = Food.objects.create(
            category=additions,
            is_vegan=False,
            is_special=False,
            code=9,
            internal_code=900,
            name_ru='Мёд',
            description_ru='Порция мёда',
            description_en=None,
            description_ch=None,
            cost='25.00',
            is_publish=True,
        )

        tea.additional.add(sugar, honey)

        Food.objects.create(
            category=drinks,
            is_vegan=False,
            is_special=False,
            code=6,
            internal_code=600,
            name_ru='Секретный напиток',
            description_ru='Не должен попасть в выдачу',
            description_en=None,
            description_ch=None,
            cost='404.00',
            is_publish=False,
        )

        Food.objects.create(
            category=hidden,
            is_vegan=False,
            is_special=False,
            code=7,
            internal_code=700,
            name_ru='Скрытая еда',
            description_ru='Категория должна исчезнуть из ответа',
            description_en=None,
            description_ch=None,
            cost='404.00',
            is_publish=False,
        )

        self.stdout.write(self.style.SUCCESS('Test data created'))