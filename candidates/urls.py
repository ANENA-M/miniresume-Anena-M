from django.urls import path
from .views import (
    CandidateCreateView,
    CandidateListView,
    CandidateDetailView,
    CandidateDeleteView
)

urlpatterns = [
    path('create/', CandidateCreateView.as_view(), name='candidate-create'),
    path('list/', CandidateListView.as_view(), name='candidate-list'),
    path('<int:pk>/', CandidateDetailView.as_view(), name='candidate-detail'),
    path('delete/<int:pk>/', CandidateDeleteView.as_view(), name='candidate-delete'),
]