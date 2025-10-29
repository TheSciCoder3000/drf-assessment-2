from django.urls import path
from .views import QuotesListCreateView, QuoteDetailView


urlpatterns = [
    path('', QuotesListCreateView.as_view(), name='quote-list-create'),
    path('<int:pk>/', QuoteDetailView.as_view(), name='quote-detail'),
]
