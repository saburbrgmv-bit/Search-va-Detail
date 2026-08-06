from django.contrib import admin
from .models import Course

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):

  list_display =  ['slug', 'title', 'teacher', 'image', 'price']
  list_filter = ['teacher']


