from django.db.models import Prefetch
from rest_framework.generics import ListAPIView
from .models import Food, FoodCategory
from .serializers import FoodListSerializer


class FoodListView(ListAPIView):
    serializer_class = FoodListSerializer

    def get_queryset(self):
        published_foods = Food.objects.filter(
            is_publish=True,
        ).prefetch_related("additional")

        return (
            FoodCategory.objects.filter(food__is_publish=True)
            .distinct()
            .prefetch_related(
                Prefetch("food", queryset=published_foods),
            )
            # Порядок категорий оставлен по FoodCategory.Meta.ordering,
            # так как в ТЗ нет отдельного требования по сортировке,
            # а пример JSON противоречит объявленному порядку модели
            # .order_by("order_id", "id")
        )
