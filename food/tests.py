from rest_framework.test import APITestCase

from .models import Food, FoodCategory


class FoodListAPITestCase(APITestCase):
    def setUp(self):
        self.drinks = FoodCategory.objects.create(
            name_ru="Напитки",
            name_en=None,
            name_ch=None,
            order_id=10,
        )

        self.bakery = FoodCategory.objects.create(
            name_ru="Выпечка",
            name_en=None,
            name_ch=None,
            order_id=20,
        )

        self.additions = FoodCategory.objects.create(
            name_ru="Допы",
            name_en=None,
            name_ch=None,
            order_id=30,
        )

        self.hidden_category = FoodCategory.objects.create(
            name_ru="Скрытая категория",
            name_en=None,
            name_ch=None,
            order_id=40,
        )

        self.empty_category = FoodCategory.objects.create(
            name_ru="Пустая категория",
            name_en=None,
            name_ch=None,
            order_id=50,
        )

        self.tea = Food.objects.create(
            category=self.drinks,
            is_vegan=False,
            is_special=False,
            code=1,
            internal_code=100,
            name_ru="Чай",
            description_ru="Чай 100 гр",
            description_en=None,
            description_ch=None,
            cost="123.00",
            is_publish=True,
        )

        self.cola = Food.objects.create(
            category=self.drinks,
            is_vegan=False,
            is_special=False,
            code=2,
            internal_code=200,
            name_ru="Кола",
            description_ru="Кола",
            description_en=None,
            description_ch=None,
            cost="123.00",
            is_publish=True,
        )

        self.sprite = Food.objects.create(
            category=self.drinks,
            is_vegan=False,
            is_special=False,
            code=3,
            internal_code=300,
            name_ru="Спрайт",
            description_ru="Спрайт",
            description_en=None,
            description_ch=None,
            cost="123.00",
            is_publish=True,
        )

        self.baikal = Food.objects.create(
            category=self.drinks,
            is_vegan=False,
            is_special=False,
            code=4,
            internal_code=400,
            name_ru="Байкал",
            description_ru="Байкал",
            description_en=None,
            description_ch=None,
            cost="123.00",
            is_publish=True,
        )

        self.croissant = Food.objects.create(
            category=self.bakery,
            is_vegan=False,
            is_special=True,
            code=5,
            internal_code=500,
            name_ru="Круассан",
            description_ru="Слоёная выпечка",
            description_en=None,
            description_ch=None,
            cost="199.00",
            is_publish=True,
        )

        self.secret_drink = Food.objects.create(
            category=self.drinks,
            is_vegan=False,
            is_special=False,
            code=6,
            internal_code=600,
            name_ru="Секретный напиток",
            description_ru="Не должен попасть в выдачу",
            description_en=None,
            description_ch=None,
            cost="999.00",
            is_publish=False,
        )

        self.hidden_food = Food.objects.create(
            category=self.hidden_category,
            is_vegan=False,
            is_special=False,
            code=7,
            internal_code=700,
            name_ru="Скрытая еда",
            description_ru="Категория должна исчезнуть из ответа",
            description_en=None,
            description_ch=None,
            cost="321.00",
            is_publish=False,
        )

        self.sugar = Food.objects.create(
            category=self.additions,
            is_vegan=True,
            is_special=False,
            code=8,
            internal_code=800,
            name_ru="Сахар",
            description_ru="Порция сахара",
            description_en=None,
            description_ch=None,
            cost="10.00",
            is_publish=True,
        )

        self.honey = Food.objects.create(
            category=self.additions,
            is_vegan=False,
            is_special=False,
            code=9,
            internal_code=900,
            name_ru="Мёд",
            description_ru="Порция мёда",
            description_en=None,
            description_ch=None,
            cost="25.00",
            is_publish=True,
        )

        self.tea.additional.add(self.sugar, self.honey)

    def test_foods_endpoint_returns_only_categories_with_published_food(self):
        response = self.client.get("/api/v1/foods/")

        self.assertEqual(response.status_code, 200)

        data = response.json()
        category_names = [item["name_ru"] for item in data]

        self.assertIn("Напитки", category_names)
        self.assertIn("Выпечка", category_names)
        self.assertIn("Допы", category_names)

        self.assertNotIn("Скрытая категория", category_names)
        self.assertNotIn("Пустая категория", category_names)

    def test_hidden_food_is_not_returned_inside_visible_category(self):
        response = self.client.get("/api/v1/foods/")
        self.assertEqual(response.status_code, 200)

        data = response.json()
        drinks = next(item for item in data if item["name_ru"] == "Напитки")
        drink_names = [food["name_ru"] for food in drinks["foods"]]

        self.assertIn("Чай", drink_names)
        self.assertIn("Кола", drink_names)
        self.assertIn("Спрайт", drink_names)
        self.assertIn("Байкал", drink_names)

        self.assertNotIn("Секретный напиток", drink_names)

    def test_additional_field_returns_internal_codes(self):
        response = self.client.get("/api/v1/foods/")
        self.assertEqual(response.status_code, 200)

        data = response.json()
        drinks = next(item for item in data if item["name_ru"] == "Напитки")
        tea = next(food for food in drinks["foods"] if food["name_ru"] == "Чай")

        self.assertEqual(sorted(tea["additional"]), [800, 900])
