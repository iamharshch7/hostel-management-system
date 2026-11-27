"""Views for students app."""
from django.shortcuts import render
from django.views.generic import ListView, DetailView, CreateView, UpdateView
from django.urls import reverse_lazy
from .models import Student, StudentVerification


class StudentListView(ListView):
    """View for listing all students."""
    model = Student
    template_name = 'students/student_list.html'
    context_object_name = 'students'
    paginate_by = 20
    


class StudentDetailView(DetailView):
    """View for student details."""
    model = Student
    template_name = 'students/student_detail.html'
    context_object_name = 'student'
    


class StudentVerificationView(ListView):
    """View for listing student verification requests."""
    model = StudentVerification
    template_name = 'students/verification_list.html'
    context_object_name = 'verifications'
    queryset = StudentVerification.objects.filter(status='pending')
