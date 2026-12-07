from rest_framework.pagination import LimitOffsetPagination  # type: ignore


class OptionalLimitOffsetPagination(LimitOffsetPagination):
    """Пагинация применяется, только если в запросе есть limit или offset."""

    def paginate_queryset(self, queryset, request, view=None):
        params = request.query_params
        if 'limit' not in params and 'offset' not in params:
            return None
        return super().paginate_queryset(queryset, request, view)
