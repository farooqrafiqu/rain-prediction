from django.urls import path
from .views import PredictionView, PredictionResultView

urlpatterns = [
    path('', PredictionView.as_view(), name='prediction'),
    path('result/', PredictionResultView.as_view(), name='prediction-result'),
]