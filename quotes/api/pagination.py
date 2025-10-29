from rest_framework.pagination import PageNumberPagination


class QuoteSetPagination(PageNumberPagination):
    page_size = 2
