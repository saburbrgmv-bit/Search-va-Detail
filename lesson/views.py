from django.shortcuts import render
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
from django.urls import reverse_lazy
from .models import Course
from .forms import  CourseForm

class CourseListView(ListView):
   model = Course
   template_name = 'index.html'
   context_object_name = 'lessons'
   paginate_by = 1


   def get_queryset(self):
      queryset =  super().get_queryset()

      query = self.request.GET.get('q', '')
      if query:
         queryset = queryset.filter(title__icontains=query)

      return queryset

class CourseCreateView(CreateView):
   model = Course
   template_name = 'form.html'
   form_class = CourseForm
   success_url = reverse_lazy('lessons')

class CourseUpdateView(UpdateView):
   model = Course
   template_name = 'update.html'
   form_class = CourseForm
   success_url = reverse_lazy('lessons')

class CourseDeleteView(DeleteView):
   model = Course
   template_name = 'delete.html'
   success_url = reverse_lazy('lessons')

class CourseDetailView(DetailView):
    model = Course
    template_name = 'detail.html'
    context_object_name = 'lessons'