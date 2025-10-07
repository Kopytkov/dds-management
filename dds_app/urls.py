from django.urls import path
from .views import DDSListView, DDSCreateView, DDSUpdateView, DDSDeleteView, get_categories, get_subcategories

urlpatterns = [
    path('', DDSListView.as_view(), name='dds_list'),
    path('create/', DDSCreateView.as_view(), name='dds_create'),
    path('<int:pk>/update/', DDSUpdateView.as_view(), name='dds_update'),
    path('<int:pk>/delete/', DDSDeleteView.as_view(), name='dds_delete'),
    path('api/categories/', get_categories, name='get_categories'),
    path('api/subcategories/', get_subcategories, name='get_subcategories'),
]