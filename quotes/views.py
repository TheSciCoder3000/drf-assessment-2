from rest_framework import generics
from quotes.models import Quote
from .api.serializers import QuoteSerializer
from .api.permissions import IsAdminOrReadOnly
from .api.pagination import QuoteSetPagination


class QuotesListCreateView(generics.ListCreateAPIView):
    queryset = Quote.objects.all().order_by('-created_at')
    serializer_class = QuoteSerializer
    permission_classes = [IsAdminOrReadOnly]
    pagination_class = QuoteSetPagination


class QuoteDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Quote.objects.all()
    serializer_class = QuoteSerializer
    permission_classes = [IsAdminOrReadOnly]
