from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from .views import *

urlpatterns = [
  path("", CourseListView.as_view(), name="lesson_list"),
  path("create/", CourseCreateView.as_view(), name="lesson_create"),
  path("update/<int:pk>/", CourseUpdateView.as_view(), name="lesson_update"),
  path("delete/<int:pk>/", CourseDeleteView.as_view(), name="lesson_delete"),
  path("detail/<int:pk>/", CourseDetailView.as_view(), name="lesson_detail"),


] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
